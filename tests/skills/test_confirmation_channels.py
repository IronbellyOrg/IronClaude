"""Pin the three valid channels of a person's confirmation (owner decision D3, option 1,
extended by the owner on 2026-12-08).

A person's confirmation of a Ruling, a grant row or a pass record counts only when it
is (a) their own chat message, (b) a dashboard response or (c) a coordinator's relay of
the person's own confirmation that quotes the person's words and names the exact scope,
and nothing else. The definition lives once in the worker contract (WC-3); the
implement skill's qa.md and ledger.md point to it. The dashboard clause applies only
once the dashboard answer path is released; the relay clause has no release gate. A
relay of a Ruling also carries the date and the Relay limit (only the coordinator now
bound to the worker's Run, only in the brief of a Task of that Run); the freeze section
has the "Ruling relayed" state and its refusal prefix, and the same recorded pieces
(the exact scope, the date, the relaying coordinator's name) are pinned in the
contract, ledger.md and qa.md. These tests pin that wording, not the dashboard feature
itself. CI-safe, no network.
"""

import re
from pathlib import Path

_REPO = Path(__file__).resolve().parents[2]
_CONTRACT = _REPO / "src" / "superclaude" / "core" / "WORKER-CONTRACT.md"
_IMPL = _REPO / "src" / "superclaude" / "skills" / "sc-implement-protocol" / "refs"
_QA = _IMPL / "qa.md"
_LEDGER = _IMPL / "ledger.md"
CHANNELS = (
    "(a) chat, the person's own chat message in the current conversation",
    "(b) dashboard, a dashboard response, meaning an answer row created through the "
    "dashboard under that person's authenticated login, for the question id whose "
    "text names the exact scope, recorded with the channel (dashboard), the person "
    "id, the question id and the time",
    "(c) relay, a coordinator's relay of the person's own confirmation from the "
    "coordinator's own chat session, which quotes the person's words and names the "
    "exact scope, recorded with the channel (relay), the relaying coordinator's name, "
    "the person's quoted words and the date",
)
SCOPE = (
    "A confirmation of a Ruling, a grant row or a pass record counts only when it "
    "is one of these three channels, naming the exact scope"
)
RELAY_QUOTES = "which quotes the person's words and names the exact scope"
NO_RELAY_GATE = "clause (c) has no release gate"
NEVER_COUNTS = (
    "another agent's message",
    "a coordinator's own word, inference or summary",
    "a relay that does not quote the person's words or is not specific to the exact scope",
    "any file",
    "silence",
    "a generic go-ahead",
    "an answer to a different question or a different scope",
    "a row written by an agent's login",
    "a row that the person's own login did not create",
)
TIMING = (
    "clause (b) alone takes effect only when the dashboard answer path is released "
    "(the release 1.8 gates pass); until then clauses (a) and (c) count"
)
RULING_REGEX = re.compile(r"^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$")
# a line that names a relay or a coordinator's reply must say it does not count
RELAY = re.compile(r"coordinator's reply|relay of a message|coordinator's relay")
NEGATORS = ("never", "not acceptance", "is not", "not count")
# the one line that defines clause (c) is exempt from the negator rule: it is the
# definition of the relay that does count
CLAUSE_C_DEFINITION = (
    "(c) relay, a coordinator's relay of the person's own confirmation"
)
# the Relay limit: pieces of the one "**Relay limit:**" sentence of the Scope bullet
RELAY_LIMIT = (
    "the coordinator now bound to the Run the worker is bound to",
    "only in the brief of a Task of that Run",
    "(a Ruling halt is never asked)",
    "a peer coordinator (WC-18)",
    "from a coordinator that no longer holds that Run, by any other route, or whose "
    "ownership cannot be resolved never counts",
    "never counts",
    "a Ruling recorded earlier that was eligible stays valid",
    "A WC-17 plan approval keeps its reply route.",
    "the worker runs it after every other check and before it appends",
    "It does not authenticate a person, does not tie that conversation to the Run, "
    "and does not stop a program of the same system user.",
)
UNATTENDED = "An `--unattended` run never writes a Ruling line itself."
# the "Ruling relayed" freeze state; the first two are counted (they occur twice)
FREEZE_RELAY = (
    '"Ruling relayed"',
    "first step of the resume Task",
    "relay record refused:",
    "never supplies it",
    "a relay alone is never a reason to ask for a second confirmation",
    # owner ruling 2026-12-12: a person-written Ruling that fails (2) to (4) keeps its
    # own-session route
    "in their own session when a Ruling the person wrote fails condition (2), (3) or (4)",
    UNATTENDED,
)
MIN_COUNT = {'"Ruling relayed"': 2, "relay record refused:": 2}
RELAY_RECORD = "the exact scope, the date and the relaying coordinator's name"
FREEZE_HEADING = "### After an `/sc:implement` stop"


def _never_counts_line(text: str) -> str:
    """The one line of the definition that lists what never counts."""
    for line in text.splitlines():
        if "**What never counts:**" in line:
            return line
    return ""


def _line_with(text: str, marker: str) -> str:
    """The first line that holds the marker, or an empty string."""
    return next((ln for ln in text.splitlines() if marker in ln), "")


def _freeze_section(text: str) -> str:
    """The freeze procedure, from its heading to the next level-3 heading."""
    start = text.find(FREEZE_HEADING)
    if start < 0:
        return ""
    end = text.find("\n### ", start + 1)
    return text[start:] if end < 0 else text[start:end]


def _scope_of(text: str, piece: str) -> str:
    """The one line or section that has to hold a piece."""
    if piece in RELAY_LIMIT:
        return _line_with(text, "**Relay limit:**")
    if piece in (UNATTENDED, RELAY_RECORD):
        return _line_with(text, "**Recording:**")
    return _freeze_section(text)


def _without(text: str, piece: str) -> str:
    """A throwaway copy with one occurrence of the piece removed from its own scope."""
    scope = _scope_of(text, piece)
    assert piece in scope, piece
    return text.replace(scope, scope.replace(piece, "", 1), 1)


def missing_relay_record(text: str) -> list:
    """Return the relay record pin when a file does not name scope, date and coordinator."""
    return [] if RELAY_RECORD in text else [RELAY_RECORD]


def missing_from_contract(text: str) -> list:
    """Return what the contract text lacks of the single definition."""
    gaps = [c for c in CHANNELS if c not in text]
    if SCOPE not in text:  # a chat confirmation must name the exact scope
        gaps.append(SCOPE)
    never_line = _never_counts_line(text)
    gaps += [n for n in NEVER_COUNTS if n not in never_line]
    if TIMING not in text:
        gaps.append(TIMING)
    for phrase in (RELAY_QUOTES, NO_RELAY_GATE):
        if phrase not in text:
            gaps.append(phrase)
    for phrase in ('"executor-invented approval"', "another agent's message"):
        if phrase not in text:
            gaps.append(phrase)
    # each piece must sit in its own line or section, not just somewhere in the file
    for piece in RELAY_LIMIT + FREEZE_RELAY:
        if _scope_of(text, piece).count(piece) < MIN_COUNT.get(piece, 1):
            gaps.append(piece)
    gaps += missing_relay_record(_scope_of(text, RELAY_RECORD))
    return gaps


def _contract() -> str:
    return _CONTRACT.read_text(encoding="utf-8")


def test_contract_defines_the_three_channels_the_nothing_else_list_and_the_timing():
    assert missing_from_contract(_contract()) == []


def test_contract_names_the_owner_rule_and_the_recording_rule():
    text = _contract()
    assert "a chat message OR dashboard response counts and nothing else" in text
    assert (
        "Coordinators relaying confirmations from their chat sessions from the user "
        "specific to what needs confirmed also counts"
    ) in text
    assert "the person is never asked to write a file" in text
    assert "the answer row id (dashboard)" in text
    assert "the relaying coordinator's name" in text


def test_a_dashboard_response_counts_everywhere_the_person_confirms():
    text = _contract()
    assert "**Scope (everywhere the person confirms):**" in text
    assert "a dashboard response counts as much as a chat message" in text
    assert "and so does a coordinator's relay that meets clause (c)" in text
    # the issue plan approval (WC-17 and the issue-pipeline bullet) takes the dashboard
    # response or the coordinator's relay too, and never the coordinator's own word
    assert (
        "the person's dashboard response, or the coordinator's relay of the person's "
        "approval, each as WC-3 defines it"
    ) in text
    assert "never the coordinator's own word" in text


def test_a_relay_counts_only_when_it_quotes_the_persons_words_and_names_the_scope():
    text = _contract()
    assert RELAY_QUOTES in text
    # a throwaway copy without the requirement: the checker must report it
    assert RELAY_QUOTES in missing_from_contract(text.replace(RELAY_QUOTES, ""))


def test_a_generic_relay_and_the_coordinators_own_word_are_in_the_never_counts_bullet():
    text = _contract()
    line = _never_counts_line(text)
    own = "a coordinator's own word, inference or summary"
    generic = (
        "a relay that does not quote the person's words or is not specific to the "
        "exact scope"
    )
    assert own in line
    assert generic in line
    # throwaway copies with the item removed from the list line only
    assert own in missing_from_contract(text.replace(line, line.replace(own, "x")))
    assert generic in missing_from_contract(
        text.replace(line, line.replace(generic, "x"))
    )


def test_the_relay_clause_has_no_release_gate():
    text = _contract()
    timing = next(ln for ln in text.splitlines() if "**Timing:**" in ln)
    assert NO_RELAY_GATE in timing
    # only clause (b) is gated on the release of the dashboard answer path
    assert "clause (b) alone takes effect only when the dashboard answer path" in timing
    assert NO_RELAY_GATE in missing_from_contract(text.replace(NO_RELAY_GATE, ""))


def test_the_checker_fails_when_a_required_piece_is_removed():
    # throwaway copies of the text; the repository file is never touched
    text = _contract()
    assert TIMING in text
    assert missing_from_contract(text.replace(TIMING, "")) == [TIMING]
    assert SCOPE in text
    unscoped = text.replace(", naming the exact scope: (a) chat", ": (a) chat")
    assert unscoped != text
    assert SCOPE in missing_from_contract(unscoped)
    line = _never_counts_line(text)
    assert line
    for item in NEVER_COUNTS:
        # remove the item from the list line only; the same words elsewhere stay
        gaps = missing_from_contract(text.replace(line, line.replace(item, "x")))
        assert item in gaps, item
    # the date, the Relay limit, the "Ruling relayed" state, the recorder step, the
    # refusal prefix and the unattended sentence: dropping one occurrence is reported
    for piece in RELAY_LIMIT + FREEZE_RELAY + (RELAY_RECORD,):
        assert piece in missing_from_contract(_without(text, piece)), piece
    # a copy of the Recording line without the date is reported
    no_date = RELAY_RECORD.replace(", the date", "")
    assert no_date != RELAY_RECORD
    assert RELAY_RECORD in missing_from_contract(text.replace(RELAY_RECORD, no_date))
    # the pieces are read from their own line or section: the same words in a
    # different place do not satisfy the pin
    recording = _line_with(text, "**Recording:**")
    moved = text.replace(recording, recording.replace(UNATTENDED, ""), 1) + UNATTENDED
    assert UNATTENDED in missing_from_contract(moved)


def test_the_relay_limit_the_freeze_states_and_the_recorded_pieces_are_pinned():
    text = _contract()
    assert missing_from_contract(text) == []
    for piece in RELAY_LIMIT + FREEZE_RELAY + (RELAY_RECORD,):
        scope = _scope_of(text, piece)
        assert scope.count(piece) >= MIN_COUNT.get(piece, 1), piece
    # the Relay limit sits in the Scope bullet, so WC-3 gains no line
    assert "**Relay limit:**" in _line_with(
        text, "**Scope (everywhere the person confirms):**"
    )
    # the freeze section has the relay state before the numbered check
    freeze = _freeze_section(text)
    assert freeze.index('"Ruling relayed"') < freeze.index(
        "3. *Check before a resume Task"
    )


def test_the_relay_record_names_scope_date_and_coordinator_in_all_three_files():
    contract_line = _line_with(_contract(), "**Recording:**")
    texts = {
        "contract Recording bullet": contract_line,
        "ledger.md": _LEDGER.read_text(encoding="utf-8"),
        "qa.md": _QA.read_text(encoding="utf-8"),
    }
    for name, text in texts.items():
        assert missing_relay_record(text) == [], name
        # a copy without the date is reported
        assert missing_relay_record(
            text.replace(RELAY_RECORD, RELAY_RECORD.replace(", the date", ""))
        ) == [RELAY_RECORD], name


def test_the_ledger_relay_example_names_the_task_and_carries_a_date():
    ledger = _LEDGER.read_text(encoding="utf-8")
    examples = [
        x for x in ledger.splitlines() if x.startswith("T2: Ruling:") and "relay" in x
    ]
    assert len(examples) == 1, examples
    line = examples[0]
    assert RULING_REGEX.match(line)
    assert re.search(r"\d{4}-\d{2}-\d{2}", line)
    quoted = re.search(r'"([^"]+)"', line)
    assert quoted and "T2" in quoted.group(1), line
    # the quoted words name the accepted scope too, the words after "accept T2 " in <what>
    # the scope starts with a non-space and ends before the space and ";": it cannot be blank
    scope = re.match(r"T2: Ruling: accept T2\s+(\S[^;]*?)\s*;", line)
    assert scope and scope.group(1) in quoted.group(1), line


def test_the_installed_primitives_never_name_a_checkout_path():
    for path in (_QA, _LEDGER):
        assert "src/superclaude" not in path.read_text(encoding="utf-8"), path.name


def test_qa_points_to_the_definition_and_names_the_three_channels():
    qa = _QA.read_text(encoding="utf-8")
    assert "`~/.claude/WORKER-CONTRACT.md` (WC-3)" in qa
    assert (
        "the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once: "
        "a chat message in the current conversation, a dashboard response, or a "
        "coordinator's relay of the person's own confirmation that quotes the "
        "person's words and names the exact scope"
    ) in qa
    assert "until then chat and a specific relay count" in qa
    assert "through any of the three channels" in qa
    assert "another agent's message" in qa
    assert "executor-invented approval" in qa
    # E-NO-RULING still stops for the cases that are not one of the three channels
    assert (
        "`--force`, missing/ambiguous confirmation, or executor-invented approval" in qa
    )
    assert "STOP `E-NO-RULING`" in qa
    assert "src/superclaude" not in qa


def _ruling_paragraph(path: Path) -> str:
    found = [
        ln
        for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.startswith("A Ruling counts only when it is eligible")
    ]
    assert len(found) == 1, path
    return found[0]


def test_the_ruling_paragraph_keeps_the_three_channels_and_the_commit_boundary():
    paragraph = _ruling_paragraph(_QA)
    # the definition, the release timing and the never-counts reference
    assert (
        "the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once"
        in paragraph
    )
    assert (
        "The dashboard channel takes effect only when the dashboard answer path is "
        "released (the release 1.8 gates pass); until then chat and a specific relay "
        "count."
    ) in paragraph
    assert "A clear confirmation through any of the three channels" in paragraph
    assert "neither is anything else that WC-3 lists as never counting" in paragraph
    # integration's eligibility rule and its commit-boundary cost disclosure
    assert "eligible under the Ruling eligibility rule in `refs/retry.md`" in paragraph
    assert (
        "when the current `run` line is `on`, the cost-if-wrong says that the accepted "
        "task will be committed at the next boundary (the Ruling itself still "
        "authorizes no commit, `refs/ledger.md`, Ruling section)"
    ) in paragraph
    assert "authorizes only that explained scope" in paragraph


def test_no_rule_text_lets_a_coordinator_relay_count():
    for path in (_CONTRACT, _QA, _LEDGER):
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if CLAUSE_C_DEFINITION in line:
                continue  # the one line that defines the relay that does count
            if RELAY.search(line):
                assert any(neg in line for neg in NEGATORS), (
                    f"{path.name}:{n}: {line[:120]}"
                )


def test_ledger_ruling_regex_matches_the_chat_and_the_dashboard_example():
    ledger = _LEDGER.read_text(encoding="utf-8")
    assert "^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$" in ledger
    examples = [x for x in ledger.splitlines() if x.startswith("T2: Ruling:")]
    chat = [x for x in examples if "user confirmed in current conversation" in x]
    dash = [x for x in examples if "dashboard answer row" in x]
    assert chat and dash
    assert all(RULING_REGEX.match(x) for x in chat + dash)


# --- The governed route (issue 1346) -------------------------------------------------
# A governed work agent asks once through its own `ask` when /sc:implement halts for a
# Ruling; the coordinator's relay counts only as the reply to that ask. Each pin below
# names its own scope (one line, one block or one table row) and a count, so the same
# words elsewhere do not satisfy it.
_LAUNCH = (
    _REPO
    / "src"
    / "superclaude"
    / "skills"
    / "sc-issue-protocol"
    / "templates"
    / "launch-prompt.md"
)
_REFERENCE = (
    _REPO / "docs" / "architecture" / "SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md"
)
GOVERNED_LABEL = '"Ruling relayed to a governed work agent"'
RECORDER_CLAUSE = (
    "for a governed work agent, which has no resume Task, the recorder is that agent "
    "itself, from the reply to its own `ask` that meets the Governed route of WC-3, "
    "before it runs `/sc:implement` again"
)
OWN_SESSION_ROUTE = (
    "it sends them to run `/sc:implement` in their own session when a Ruling the "
    "person wrote fails condition (2), (3) or (4)"
)
# how often each existing pinned piece occurred in its own scope on the unedited text
# of origin/integration (dd1ba3ebb), counted once with the helpers above
START_COUNTS = {
    **{piece: 1 for piece in RELAY_LIMIT + FREEZE_RELAY + (RELAY_RECORD,)},
    '"Ruling relayed"': 2,
    "relay record refused:": 2,
}


def _starting(text: str, start: str) -> str:
    """The first line that starts with the given text, or an empty string."""
    return next((ln for ln in text.splitlines() if ln.startswith(start)), "")


def _answers_block(text: str) -> str:
    """The `**Answers and acks.**` block, up to the line before the typed copy."""
    start = text.find("**Answers and acks.**")
    end = text.find("The typed copy is one line:", start) if start >= 0 else -1
    return "" if start < 0 or end < 0 else text[start:end]


def _launch_common(text: str) -> str:
    """The `common` block of the launch prompt template."""
    start = text.find("<!-- block:common -->")
    if start < 0:
        return ""
    end = text.find("<!-- block:", start + 1)
    return text[start:] if end < 0 else text[start:end]


GOVERNED_SCOPES = {
    "definition": lambda t: _starting(t, "- **Governed work agent**"),
    "halt bullet": lambda t: _starting(t, "  - A Ruling halt is never asked"),
    "relay limit": lambda t: _line_with(t, "**Relay limit:**"),
    "recording": lambda t: _line_with(t, "**Recording:**"),
    "freeze": _freeze_section,
    "section 4": lambda t: _starting(
        t, "- **Ruling relayed to a governed work agent.**"
    ),
    "answers": _answers_block,
    "launch common": _launch_common,
    "ruling halt": lambda t: _starting(_launch_common(t), "Ruling halt:"),
    # located by the relay recorder sentence that comes before the governed clause
    "recorder line": lambda t: _line_with(
        t, "the recorder is the recording step of the designated resume Task"
    ),
    "lifting row": lambda t: _starting(t, "| Lifting ("),
    "check 7 row": lambda t: _starting(t, "| Check (7) ("),
}
# (file, scope, piece, how often the piece occurs in that scope)
GOVERNED_PINS = (
    (
        "contract",
        "definition",
        "a relayed Ruling comes back as the reply to that ask",
        1,
    ),
    (
        "contract",
        "halt bullet",
        "A governed work agent is the one exception to this bullet",
        1,
    ),
    ("contract", "relay limit", "or by the Governed route below", 1),
    ("contract", "relay limit", "**Governed route:**", 1),
    (
        "contract",
        "relay limit",
        "only as the reply to that agent's own `ask` for the halted Ruling",
        1,
    ),
    ("contract", "relay limit", "a relay typed into its terminal", 1),
    (
        "contract",
        "recording",
        "A governed work agent records the Ruling line itself",
        1,
    ),
    (
        "contract",
        "recording",
        "a second line that starts `relay record refused:`",
        1,
    ),
    # the edited intro of item 2 holds one occurrence, the sub-bullet label the other
    ("contract", "freeze", GOVERNED_LABEL, 2),
    ("contract", "section 4", "replies to that ask", 1),
    ("contract", "section 4", "names every halted task id the ask named", 1),
    ("contract", "section 4", "never types the relay into the agent's terminal", 1),
    ("contract", "section 4", "creates no resume Task in that worktree", 1),
    ("contract", "section 4", "has no relay route", 1),
    ("contract", "section 4", "terminal send", 0),
    (
        "contract",
        "answers",
        "A reply that carries a relayed Ruling is never copied into a terminal",
        1,
    ),
    ("launch", "launch common", "src/superclaude", 0),
    # the common block already holds `DECISION NEEDED:` in its `Marker rule:` paragraph,
    # so these three are counted inside the `Ruling halt:` paragraph only
    ("launch", "ruling halt", "DECISION NEEDED:", 1),
    ("launch", "ruling halt", "relay record refused:", 1),
    ("launch", "ruling halt", "~/.claude/WORKER-CONTRACT.md", 1),
    ("qa", "recorder line", RECORDER_CLAUSE, 1),
    ("ledger", "recorder line", RECORDER_CLAUSE, 1),
    ("doc", "lifting row", '"Ruling relayed"', 1),
    ("doc", "lifting row", GOVERNED_LABEL, 1),
    ("doc", "lifting row", "relay record refused:", 1),
    ("doc", "lifting row", "ledger in the matching state", 0),
    ("doc", "check 7 row", OWN_SESSION_ROUTE, 1),
)


def governed_gaps(texts: dict) -> list:
    """Return the (scope, piece) pairs whose count in their own scope is wrong."""
    gaps = []
    for file, scope_name, piece, expected in GOVERNED_PINS:
        scope = GOVERNED_SCOPES[scope_name](texts[file])
        if not scope:
            gaps.append((scope_name, "<scope missing>"))
        elif scope.count(piece) != expected:
            gaps.append((scope_name, piece))
    halts = [
        ln
        for ln in _launch_common(texts["launch"]).splitlines()
        if ln.startswith("Ruling halt:")
    ]
    if len(halts) != 1:  # exactly one paragraph, so the pins above read that one
        gaps.append(("launch common", "Ruling halt:"))
    return gaps


def repeated_pieces(text: str) -> list:
    """Return the existing pinned pieces whose count differs from the start count."""
    return [p for p, n in START_COUNTS.items() if _scope_of(text, p).count(p) != n]


def _governed_texts() -> dict:
    return {
        "contract": _contract(),
        "launch": _LAUNCH.read_text(encoding="utf-8"),
        "qa": _QA.read_text(encoding="utf-8"),
        "ledger": _LEDGER.read_text(encoding="utf-8"),
        "doc": _REFERENCE.read_text(encoding="utf-8"),
    }


def _changed(texts: dict, pin: tuple, move: bool = False) -> dict:
    """A throwaway copy: one occurrence removed from the scope, or an absent piece added.

    With move=True the removed piece is also appended at the end of the file, so the
    same words sit in a different place.
    """
    file, scope_name, piece, expected = pin
    text = texts[file]
    scope = GOVERNED_SCOPES[scope_name](text)
    assert scope, pin
    new_scope = scope.replace(piece, "", 1) if expected else scope + " " + piece
    assert new_scope != scope, pin
    changed = text.replace(scope, new_scope, 1)
    return {**texts, file: changed + "\n" + piece if move else changed}


def test_the_governed_route_pieces_are_pinned_in_their_own_scope():
    texts = _governed_texts()
    assert governed_gaps(texts) == []
    # the quoted short form is not the start of the quoted long one
    row = GOVERNED_SCOPES["lifting row"](texts["doc"])
    assert row.count('"Ruling relayed"') == 1
    assert row.count(GOVERNED_LABEL) == 1


def test_the_governed_checker_fails_when_a_piece_is_removed_or_added():
    texts = _governed_texts()
    for pin in GOVERNED_PINS:
        _, scope_name, piece, _ = pin
        assert (scope_name, piece) in governed_gaps(_changed(texts, pin)), pin
        if pin[3]:
            # the same words in a different place do not satisfy the pin
            assert (scope_name, piece) in governed_gaps(
                _changed(texts, pin, move=True)
            ), pin


def test_the_launch_prompt_holds_exactly_one_ruling_halt_paragraph():
    texts = _governed_texts()
    launch = texts["launch"]
    paragraph = GOVERNED_SCOPES["ruling halt"](launch)
    assert paragraph
    # a second paragraph, or none, is reported
    twice = launch.replace(paragraph, paragraph + "\n\n" + paragraph, 1)
    assert ("launch common", "Ruling halt:") in governed_gaps(
        {**texts, "launch": twice}
    )
    none = launch.replace(paragraph, "", 1)
    assert ("launch common", "Ruling halt:") in governed_gaps({**texts, "launch": none})


def test_the_existing_pinned_pieces_keep_their_start_counts():
    text = _contract()
    assert repeated_pieces(text) == []
    for piece in START_COUNTS:
        scope = _scope_of(text, piece)
        assert scope.count(piece) == START_COUNTS[piece], piece
        # a throwaway copy where the piece is written twice in its scope
        doubled = text.replace(scope, scope.replace(piece, piece + " " + piece, 1), 1)
        assert piece in repeated_pieces(doubled), piece
        # and one where it is written once less
        assert piece in repeated_pieces(_without(text, piece)), piece


# --- The relay proof (issue 1323) ---------------------------------------------
# Both relay routes send the worker through `asks verify-relay`; removing the
# sentence from either route must be reported.
PROOF_PINS = (
    (
        "freeze",
        "`superclaude asks verify-relay` for only the tasks that still need a line",
    ),
    ("recording", "it runs `superclaude asks verify-relay` (the relay proof above)"),
    ("section 4", "before it replies it runs `superclaude asks verify-relay`"),
    ("ruling halt", "run `superclaude asks verify-relay --session <id>"),
    ("ruling halt", "or whose `verify-relay` does not exit 0, is not a Ruling either"),
    (
        "section 4",
        "runs `superclaude asks halt-code` and shows each halted task's `reply:` line",
    ),
    ("freeze", "the code `superclaude asks halt-code` printed"),
)


def proof_gaps(texts: dict) -> list:
    return [
        (scope, piece)
        for scope, piece in PROOF_PINS
        if piece
        not in GOVERNED_SCOPES[scope](
            texts["launch" if scope == "ruling halt" else "contract"]
        )
    ]


def test_both_relay_routes_require_the_proof_check():
    texts = _governed_texts()
    assert proof_gaps(texts) == []
    assert "no mechanism authenticates the sender" not in texts["contract"]
    assert "cannot tell two coordinators on one Run apart" in texts["contract"]
    for scope, piece in PROOF_PINS:
        file = "launch" if scope == "ruling halt" else "contract"
        changed = {**texts, file: texts[file].replace(piece, "x")}
        assert (scope, piece) in proof_gaps(changed), piece
