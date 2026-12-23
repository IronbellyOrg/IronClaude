2d988221fe47fbfbcd0f55f5b7049ee85eecc32a
Review one task for spec compliance.

Task brief: T1: Add the relay-fit rule, label sources and machine prefix to decision_match.py
In `src/superclaude/cli/asks/decision_match.py` add, as pure functions over text and ask dicts, rules R2 to R8 of the specification (the sole-open path R1 stays in `_answer`). Labels for the fit test come from `options[].label` when the ask has a non-empty `options` list, else from a label parser for the flattened stored question (text between `Options:` and the next `Recommend:` or `Evidence:`, or the end; split on ` - ` followed by an uppercase letter or a digit; the label is the text before the first `: `; a piece with no `: ` yields no label; labels shorter than 4 characters and affirmation words such as yes, ok, sure, approved, no are dropped). The fit test: the owner's normalised words contain a label as a whole phrase, or contain a number matching `(?<![0-9A-Za-z_])[0-9]{3,}(?![0-9A-Za-z_])` that is also a whole-token number in the stored question; it is judged against the ledger row, never against transcript text. `relay_target` returns accept or a refusal with `detail` in `not_open`, `no_relay_evidence`, `several_fit`, `target_not_fit`, `affirmation_unseen`, `no_fit`, plus the candidate list: per candidate `ask_id`, `code`, `question` (80 characters), `fits` and `relay_uuid`. Add the string `<task-notification>` to the `MACHINE_PREFIXES` tuple of this file (decision_match.py:29-34) only. Write the failing tests first in `tests/asks/test_decision_matching.py` (new tests; the existing ones are not edited here).
Acceptance criteria:
- T1.AC1: The label parser returns exactly the labels "Launcher is outside the freeze" and "Launcher counts as part of the scorer" for a flattened question shaped like the stored question of q-8f5f00 (`Options: - Launcher is outside the freeze: ... - Launcher counts as part of the scorer: ... Recommend: ...`), returns no label for a question with no `Options:` block, and skips a piece with no `: `.
- T1.AC2: An ask with `options: [{"label": "Ship the launcher"}]` and no `Options:` block fits a reply containing "ship the launcher"; when `options` is non-empty the parser is not used (a mutant that ignores `options` fails this test); a competitor whose label is only in its `options` list and a reply that fits both asks is refused `several_fit`.
- T1.AC3: The number test matches 1301 in a question where it appears only inside paths such as `.../issue-1301/tests/...`, does not match `abc_1301`, full-width digits, or digits inside a `sha256=` hash, and needs 3 or more digits.
- T1.AC4: `relay_target` accepts only when the named ask is a candidate, is open and fits, and no other candidate fits; it returns `several_fit` when two fit, `target_not_fit` when only another fits, `no_fit` when none fits, `not_open` for a closed named ask and `no_relay_evidence` when the named ask is not a candidate; a bare affirmation is accepted only when the named ask is the only candidate and the caller reports the question was shown verbatim, else `affirmation_unseen`; the caller's explicit target is never evidence by itself (REQ-1628004); each candidate entry has exactly the keys `ask_id`, `code`, `question` (at most 80 characters), `fits` and `relay_uuid`.
- T1.AC5: `dm.refuse_machine_record("<task-notification>...")` returns the machine-record refusal, and the parametrised machine-record tests in `tests/asks/test_decision_matching.py` and `tests/asks/test_decision_authority.py` pass with the extra member.
- T1.AC6: The import set of `decision_match.py` after the change equals its base set (hashlib, re, dataclasses, typing, sweep.asks), checked by an AST test in `tests/asks/test_decision_matching.py` that fails when `import os` is added; `uv run pytest tests/asks/test_decision_matching.py -q` passes and the new tests failed before the change (their base-code run is appended to `./artifacts/failing-first.log`, R1:F6).
Global constraints: - The specification of every rule is `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/adversarial/merged-output.md` (read it in full: Gate 0, reader and window, relay grammar, competitors, rules R1 to R9, label parser, refusal payload, contract bullet text, docs text, test plan) plus the implementer notes in `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/REPORT.md`; where this plan and that file differ, that file wins. Every task below also points at the rules it implements, so a task read alone gives the same answer.
- A reply ending in `?` stays `context_request` with no `candidates` (specification, "Accept and refuse rules" and "Refusal payload" give `candidates` to the `ambiguous` refusal only); where REQ-1628002 asks for a candidate list for a question reply, the specification wins (R1:F15).
- `_closing_event` in `src/superclaude/cli/asks/decision_commands.py` stays the only closing-event builder and the stored `evidence` stays unchanged (a retried body must stay byte-identical: `src/superclaude/cli/asks/decision_store.py:296-308`); `match` stays `named_by_cli`; `_owner_record` (lines 422-478) stays untouched; `src/superclaude/cli/asks/decision_match.py` stays pure (no file, no clock, no Orca call); the sweep prefix tuple `src/superclaude/cli/sweep/asks.py:39-46` is not changed.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Tests are written failing first on the unchanged code, and every guard row that passes on the old code names the mutant that makes it fail. Every new transcript fixture is written compact (`json.dumps(record, ensure_ascii=False, separators=(",", ":"))`), as real transcripts are, so the reader's byte filter parses them.
- Deferred, not part of this plan: the coordinator's recording of the two original refused replies, REQ-1628008 (q-8f5f00, owner record c95bbd15-661c-4c5b-87bc-c167135db75c; q-be8830, owner record 1058960e-2b57-458d-a4ae-31e1c47d5679), which runs after this change is merged and installed; the coordinator verifies both in resolved history through `superclaude asks outstanding --json --all` without closing unrelated entries and without fabricating a replacement owner message; also deferred: the `--corrects` fit gate; the sweep detector accepting `<task-notification>` records as typed replies; an append-time lock against double closure; the "unambiguous issue reference" route beyond the number test inside the relay window.
- After the last task, the independent post review (`/sc:reflect --mode post`) and the pull request review monitor run; they are not tasks of this plan.
Start sha: 2d988221fe47fbfbcd0f55f5b7049ee85eecc32a
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/asks/decision_match.py b/src/superclaude/cli/asks/decision_match.py
index 5513fc25b..ff6d0acbf 100644
--- a/src/superclaude/cli/asks/decision_match.py
+++ b/src/superclaude/cli/asks/decision_match.py
@@ -24,13 +24,17 @@ from typing import Any
 from superclaude.cli.sweep.asks import MACHINE_PREFIXES as _DETECTOR_PREFIXES
 from superclaude.cli.sweep.asks import NUDGES
 
-# One constant of machine markers: the detector's six injected prefixes plus the three texts this
-# system sends itself. A record whose stripped text starts with a member is automated.
+# One constant of machine markers: the detector's six injected prefixes, the three texts this
+# system sends itself and the host's background-task notice (issue 1628: the host records it as a
+# typed user record, so it must not cut a relay window or pass as an owner's reply; it is added
+# here only, never to the sweep detector's tuple). A record whose stripped text starts with a
+# member is automated.
 MACHINE_PREFIXES: tuple[str, ...] = (
     *_DETECTOR_PREFIXES,
     "[ASK-RELAY]",
     "[SWEEP-CHANGE]",
     "[COORD-TYPED]",
+    "<task-notification>",
 )
 # The notice Orca types into a terminal. Verified against a live coordinator transcript on
 # 2026-12-18: "\nYou have 3 orchestration messages. Run `orca orchestration check ...`" and
@@ -191,3 +195,167 @@ def check_hash(
     if binding.result == ANSWER and payload_hash != ask.get("payload_hash"):
         return replace(binding, result=HASH_MISMATCH)
     return binding
+
+
+# --------------------------------------------------- relay fit (issue 1628, rules R2 to R8)
+#
+# A plain owner reply carries no ``q-`` code. A relay line in the coordinator's transcript only
+# NAMES a question the owner may have answered; it never proves who spoke or what they meant. So
+# the proof is judged here, from the owner's own words against the LEDGER row of each relayed ask
+# (its option labels, its numbers), never against transcript text.
+
+AFFIRMATIONS = frozenset({"yes", "ok", "sure", "approved", "no"})
+LABEL_MIN_CHARS = 4
+QUESTION_CHARS = 80  # how much of a question a candidate entry shows
+
+# Refusal details (the ``detail`` of an ``ambiguous`` refusal).
+NOT_OPEN = "not_open"
+NO_RELAY_EVIDENCE = "no_relay_evidence"
+SEVERAL_FIT = "several_fit"
+TARGET_NOT_FIT = "target_not_fit"
+AFFIRMATION_UNSEEN = "affirmation_unseen"
+NO_FIT = "no_fit"
+
+# A whole-token number: 3 or more ASCII digits with no word character on either side, so digits
+# inside a hash, an identifier (``abc_1301``) or a longer number never match, while a path such as
+# ``.../issue-1301/tests/...`` does (``-`` and ``/`` are not word characters).
+_NUMBER = re.compile(r"(?<![0-9A-Za-z_])[0-9]{3,}(?![0-9A-Za-z_])")
+_NOT_WORD = re.compile(r"[\W_]+")
+_LABEL_PIECES = re.compile(r"\s-\s(?=[A-Z0-9])")
+
+
+def _normalise(text: str) -> str:
+    """Case-folded words joined by single spaces: punctuation and layout never decide a fit."""
+    return _NOT_WORD.sub(" ", text.casefold()).strip()
+
+
+def _usable_labels(labels: list[str]) -> list[str]:
+    """Labels of 4 or more characters that are not an affirmation word."""
+    kept: list[str] = []
+    for label in labels:
+        label = label.strip()
+        if len(label) >= LABEL_MIN_CHARS and _normalise(label) not in AFFIRMATIONS:
+            kept.append(label)
+    return kept
+
+
+def parse_option_labels(question: str) -> list[str]:
+    """The option labels of a flattened stored question (``Options: - A: ... - B: ... Recommend: ...``).
+
+    The block is the text between ``Options:`` and the next ``Recommend:`` or ``Evidence:`` (or the
+    end); it is split on `` - `` followed by an uppercase letter or a digit, and the label is the
+    text before the first ``: `` of each piece. A piece with no ``: `` yields no label. Labels
+    shorter than 4 characters and affirmation words are dropped. A question with no ``Options:``
+    block has no labels.
+    """
+    start = question.find("Options:")
+    if start < 0:
+        return []
+    block = question[start + len("Options:") :]
+    ends = [i for i in (block.find("Recommend:"), block.find("Evidence:")) if i >= 0]
+    if ends:
+        block = block[: min(ends)]
+    block = block.strip()
+    if block.startswith("- "):
+        block = block[2:]
+    labels = []
+    for piece in _LABEL_PIECES.split(block):
+        head, colon, _ = piece.partition(": ")
+        if colon:
+            labels.append(head)
+    return _usable_labels(labels)
+
+
+def ask_labels(ask: dict[str, Any]) -> list[str]:
+    """The labels an ask offers: its ``options`` list when it is not empty, else the parsed question."""
+    options = ask.get("options")
+    if isinstance(options, list) and options:
+        return _usable_labels(
+            [
+                str(o.get("label") or "") if isinstance(o, dict) else str(o)
+                for o in options
+            ]
+        )
+    return parse_option_labels(str(ask.get("question") or ""))
+
+
+def words_fit(words: str, ask: dict[str, Any]) -> bool:
+    """Whether the owner's ``words`` fit the ledger row ``ask``.
+
+    F1: the normalised words contain one of the ask's labels as a whole phrase. F2: the words hold
+    a whole-token number of 3 or more digits that is also a whole-token number of the stored
+    question. Nothing else fits.
+    """
+    padded = f" {_normalise(words)} "
+    if any(f" {_normalise(label)} " in padded for label in ask_labels(ask)):
+        return True
+    numbers = set(_NUMBER.findall(words))
+    return bool(numbers & set(_NUMBER.findall(str(ask.get("question") or ""))))
+
+
+def is_bare_affirmation(words: str) -> bool:
+    """Whether every word of the reply is an affirmation word (yes, ok, sure, approved, no)."""
+    tokens = _normalise(words).split()
+    return bool(tokens) and all(token in AFFIRMATIONS for token in tokens)
+
+
+@dataclass(frozen=True)
+class RelayDecision:
+    """The outcome of ``relay_target``: accepted, or refused with a ``detail``.
+
+    ``candidates`` lists every relayed ask for the coordinator: ``ask_id``, ``code``, ``question``
+    (at most 80 characters), ``fits`` and ``relay_uuid``.
+    """
+
+    accepted: bool
+    detail: str | None
+    candidates: tuple[dict[str, Any], ...] = ()
+
+
+def relay_target(
+    words: str,
+    named: dict[str, Any],
+    candidates: list[dict[str, Any]],
+    *,
+    shown_verbatim: bool,
+) -> RelayDecision:
+    """Rules R2 to R8: may the owner's ``words`` close the ``named`` ask, given the relayed ones.
+
+    ``named`` is the ask the command was pointed at (``open`` says whether its row is open).
+    ``candidates`` is every ask relayed in the window, open or closed, with or without a code, each
+    with its ``relay_uuid``; the named ask must be one of them (the command's target is never
+    evidence by itself). ``shown_verbatim`` says the coordinator's last text before the reply
+    showed the question word for word. Pure: the caller reads the transcript and the ledger.
+    """
+    fits = {
+        str(c["ask_id"]): not is_bare_affirmation(words) and words_fit(words, c)
+        for c in candidates
+    }
+    entries = tuple(
+        {
+            "ask_id": c["ask_id"],
+            "code": c.get("code"),
+            "question": str(c.get("question") or "")[:QUESTION_CHARS],
+            "fits": fits[str(c["ask_id"])],
+            "relay_uuid": c.get("relay_uuid"),
+        }
+        for c in candidates
+    )
+
+    def refuse(detail: str) -> RelayDecision:
+        return RelayDecision(False, detail, entries)
+
+    named_id = str(named.get("ask_id"))
+    if not (named.get("open") and named.get("code")):
+        return refuse(NOT_OPEN)  # R2
+    if named_id not in fits:
+        return refuse(NO_RELAY_EVIDENCE)  # R3
+    if is_bare_affirmation(words):  # R7
+        only_named = len(fits) == 1
+        if only_named and shown_verbatim:
+            return RelayDecision(True, None, entries)
+        return refuse(AFFIRMATION_UNSEEN)
+    others = [cid for cid, fit in fits.items() if fit and cid != named_id]
+    if fits[named_id]:
+        return refuse(SEVERAL_FIT) if others else RelayDecision(True, None, entries)  # R5
+    return refuse(TARGET_NOT_FIT if others else NO_FIT)  # R6, R8
diff --git a/tests/asks/test_decision_matching.py b/tests/asks/test_decision_matching.py
index 2e4931c67..0d603d6b6 100644
--- a/tests/asks/test_decision_matching.py
+++ b/tests/asks/test_decision_matching.py
@@ -1278,3 +1278,277 @@ def test_a_no_code_record_naming_a_closed_ask_while_another_is_open_is_ambiguous
     code, out = world.say("q-000001", "no code in this one", "rec-2")
     assert (code, out["reason"]) == (2, "ambiguous")
     assert world.coord_source.read_bytes() == held
+
+
+# ------------------------------------------------ relay fit rule (issue 1628, rules R2 to R8)
+#
+# The pure half of the plain-reply rule: which labels an ask offers, whether the owner's words fit
+# an ask, and what ``relay_target`` decides over the asks a coordinator relayed. The two stored
+# questions below are the real ones (q-8f5f00, q-be8830 of the live ledger), which the old
+# whole-ledger gate refused as ``ambiguous``.
+
+Q_LAUNCHER = (
+    'Does the "freeze the scorers before scoring" rule also cover the launcher, the program that '
+    "starts the scorer? Category: owner-only Context: Pull request 1621 holds one unresolved "
+    "review comment: the Decide test harness scores from an unhashed case folder instead of the "
+    "frozen one. The fix changes only the launcher, so no frozen scorer file changes. Options: "
+    "- Launcher is outside the freeze: the worker fixes the launcher, the scorer then reads the "
+    "frozen case folder, and the finished study (owner30-s4) stays valid with no paid rerun. "
+    "- Launcher counts as part of the scorer: nothing changes for scoring now; the launcher "
+    "refuses the unfrozen folder (about 8 lines), and any later fix needs a fresh freeze and a "
+    "rerun. Recommend: Launcher is outside the freeze (Agent triage): no frozen file changes, "
+    "and the fix makes scoring read the frozen cases, which makes the freeze stronger. Evidence: "
+    "/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/brainstorm-case-dir/"
+    "recommendation.md"
+)
+Q_PRIORITY = (
+    "May I move the `## Priority` block to the top of the two release-testing body templates, "
+    "outside the plan's file list? Category: open-decision Context: Tasks 5 and 6 moved "
+    "`## Priority` to the top of the four create templates. Seven pinned tests then fail, because "
+    "`parent-body.md` and `test-body.md` must keep the create template's headings in the same "
+    "order. The plan's Constraints say these two files are not touched, so editing them needs "
+    "your yes. Options: - Move the block in both templates: I move the existing `## Priority` "
+    "heading and its one line to the top of each of the two files, like the create templates. "
+    "The seven tests pass. Part A then stays one PR with 2 more files, and the PR notes name "
+    "them. - Leave them alone: the seven tests stay red, so Part A cannot merge as it is. "
+    "Someone must fix them in another change first. Recommend: Move the block in both templates "
+    "(Agent triage): it is the smallest edit that keeps a rule the repository already pins. "
+    "Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/tests/skills/"
+    "test_release_testing_coverage.py` (line 385, `body_heading_problems`)"
+)
+OWNER_LAUNCHER = "Decision : launcher is outside the freeze for now yes"
+OWNER_PRIORITY = "1301: Yes, move the priority block to the top"
+
+
+def rt_ask(
+    n: int, question: str, *, options=None, code="auto", open_: bool = True
+) -> dict:
+    """A fold-row-shaped ask for ``relay_target``: ``open`` says whether the named row is open."""
+    return {
+        "ask_id": f"ask1:test:rec:{n:04d}#0",
+        "code": f"q-{n:06x}" if code == "auto" else code,
+        "question": question,
+        "options": options if options is not None else [],
+        "open": open_,
+    }
+
+
+def relayed(*asks: dict) -> list[dict]:
+    """The candidates of a relay window: each ask with the uuid of the record that relayed it."""
+    return [{**ask, "relay_uuid": f"relay-{i}"} for i, ask in enumerate(asks, 1)]
+
+
+SHIP = rt_ask(
+    1,
+    "Which launcher do we ship? Options: - Ship the launcher: now. - Hold the launcher: later. "
+    "Recommend: Ship the launcher.",
+)
+MOVE = rt_ask(
+    2,
+    "Move the block? Options: - Move the block in both templates: yes. - Leave them alone: no. "
+    "Evidence: /x/issue-1301/y",
+)
+THIRD = rt_ask(3, "Third? Options: - Alpha path here: a - Beta path here: b")
+
+
+def decide(words: str, named: dict, *asks: dict, shown: bool = False):
+    return dm.relay_target(words, named, relayed(*asks), shown_verbatim=shown)
+
+
+def test_the_label_parser_reads_the_flattened_question_of_q_8f5f00() -> None:
+    assert dm.parse_option_labels(Q_LAUNCHER) == [
+        "Launcher is outside the freeze",
+        "Launcher counts as part of the scorer",
+    ]
+    assert dm.parse_option_labels(Q_PRIORITY) == [
+        "Move the block in both templates",
+        "Leave them alone",
+    ]
+
+
+def test_the_label_parser_gives_no_label_without_an_options_block_or_without_a_colon() -> None:
+    assert dm.parse_option_labels("Which branch should the fix go to?") == []
+    assert dm.parse_option_labels("") == []
+    # a piece with no ": " yields no label and is skipped; the next piece still does
+    text = "Q? Options: - A plain sentence with no colon - Real label here: yes. Recommend: x"
+    assert dm.parse_option_labels(text) == ["Real label here"]
+    # the block ends at Evidence: when there is no Recommend:, and at the end of the question
+    assert dm.parse_option_labels("Q? Options: - Keep it: ok. Evidence: - Other: no") == [
+        "Keep it"
+    ]
+    assert dm.parse_option_labels("Q? Options: - Keep it: ok. - Drop it: no") == [
+        "Keep it",
+        "Drop it",
+    ]
+
+
+def test_the_label_parser_drops_short_labels_and_affirmation_words() -> None:
+    text = "Q? Options: - Yes: do it. - No: stop. - Go: now. - Approved: fine. - Ship it: now."
+    assert dm.parse_option_labels(text) == ["Ship it"]
+
+
+def test_a_non_empty_options_list_is_the_label_source_and_the_parser_is_not_used() -> None:
+    """Mutant: ignore ``options`` and parse the question text only (this test then fails)."""
+    ask = rt_ask(9, "Ship it? No options block here.", options=[{"label": "Ship the launcher"}])
+    assert dm.ask_labels(ask) == ["Ship the launcher"]
+    assert dm.words_fit("ok, ship the launcher.", ask) is True
+    assert dm.words_fit("hold the launcher", ask) is False
+    # plain strings are labels too, as ``decision_ingest._labels`` reads them
+    assert dm.ask_labels(rt_ask(9, "Q?", options=["Ship the launcher"])) == [
+        "Ship the launcher"
+    ]
+    # with a non-empty list the question's own Options block is not read
+    both = rt_ask(9, "Q? Options: - From the text: x", options=[{"label": "From the list"}])
+    assert dm.ask_labels(both) == ["From the list"]
+    # an empty list falls back to the parser
+    assert dm.ask_labels(rt_ask(9, "Q? Options: - From the text: x", options=[])) == [
+        "From the text"
+    ]
+
+
+def test_a_label_only_in_a_competitors_options_list_and_a_reply_fitting_both_is_several_fit() -> None:
+    one = rt_ask(1, "First?", options=[{"label": "Ship the launcher"}])
+    two = rt_ask(2, "Second?", options=[{"label": "Hold the release"}])
+    result = decide("ship the launcher and hold the release", one, one, two)
+    assert (result.accepted, result.detail) == (False, "several_fit")
+    assert [c["fits"] for c in result.candidates] == [True, True]
+
+
+@pytest.mark.parametrize(
+    ("words", "question", "fit"),
+    [
+        (OWNER_PRIORITY, Q_PRIORITY, True),  # 1301 only inside .../issue-1301/tests/...
+        ("see 1301.", "x issue-1301/y", True),  # punctuation is not a word character
+        ("1301", "see abc_1301 only", False),  # an underscore counts as a word character
+        ("abc_1301", "issue-1301/tests", False),
+        ("\uff11\uff13\uff10\uff11", "issue-1301/tests", False),  # full-width digits
+        ("1301", "\uff11\uff13\uff10\uff11 and issue-1301x", False),
+        ("1301", "payload sha256=3f91301a77e0 here", False),  # digits inside a hash
+        ("42", "item 42 and issue-1301/y", False),  # needs 3 or more digits
+        ("1301", "issue-13010/y", False),  # a longer run is another number
+    ],
+)
+def test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits(
+    words: str, question: str, fit: bool
+) -> None:
+    """Mutant: split the question on whitespace, or accept 2-digit numbers or substrings."""
+    assert dm.words_fit(words, rt_ask(1, question)) is fit
+
+
+def test_the_owner_words_of_both_live_exchanges_fit_only_their_own_ask() -> None:
+    launcher, priority = rt_ask(10, Q_LAUNCHER), rt_ask(11, Q_PRIORITY)
+    assert dm.words_fit(OWNER_LAUNCHER, launcher) is True  # the label, whole phrase
+    assert dm.words_fit(OWNER_LAUNCHER, priority) is False
+    assert dm.words_fit(OWNER_PRIORITY, priority) is True  # the number 1301
+    assert dm.words_fit(OWNER_PRIORITY, launcher) is False
+    assert dm.words_fit("launcher is outside", launcher) is False  # a part of a label is no fit
+
+
+def test_relay_target_accepts_only_when_the_named_ask_fits_and_no_other_candidate_does() -> None:
+    result = decide("ship the launcher please", SHIP, SHIP, MOVE, THIRD)
+    assert (result.accepted, result.detail) == (True, None)
+    assert [c["fits"] for c in result.candidates] == [True, False, False]
+
+
+def test_relay_target_refuses_several_fit_even_with_an_explicit_target() -> None:
+    """Mutant: ``fit`` always true for the named ask, or the competitor check removed."""
+    words = "ship the launcher and move the block in both templates"
+    result = decide(words, SHIP, SHIP, MOVE)
+    assert (result.accepted, result.detail) == (False, "several_fit")
+    assert [c["fits"] for c in result.candidates] == [True, True]
+
+
+def test_a_closed_competitor_still_counts_because_competitors_are_status_agnostic() -> None:
+    """Mutant: competitors filtered by outstanding (a closed relayed ask would be skipped)."""
+    closed = {**MOVE, "open": False}
+    words = "ship the launcher and move the block in both templates"
+    result = decide(words, SHIP, SHIP, closed)
+    assert (result.accepted, result.detail) == (False, "several_fit")
+
+
+def test_a_competitor_without_a_code_still_counts() -> None:
+    """Mutant: competitors filtered by code (only the named ask needs a code)."""
+    codeless = rt_ask(2, MOVE["question"], code=None)
+    words = "ship the launcher and move the block in both templates"
+    assert decide(words, SHIP, SHIP, codeless).detail == "several_fit"
+
+
+def test_relay_target_refuses_target_not_fit_when_only_another_candidate_fits() -> None:
+    result = decide("move the block in both templates", SHIP, SHIP, MOVE)
+    assert (result.accepted, result.detail) == (False, "target_not_fit")
+    assert [c["fits"] for c in result.candidates] == [False, True]
+
+
+def test_relay_target_refuses_no_fit_when_no_candidate_fits() -> None:
+    result = decide("something else entirely", SHIP, SHIP, MOVE, THIRD)
+    assert (result.accepted, result.detail) == (False, "no_fit")
+    assert [c["fits"] for c in result.candidates] == [False, False, False]
+
+
+def test_relay_target_refuses_not_open_for_a_closed_or_codeless_named_ask() -> None:
+    assert decide("ship the launcher", {**SHIP, "open": False}, SHIP).detail == "not_open"
+    assert decide("ship the launcher", {**SHIP, "code": None}, SHIP).detail == "not_open"
+
+
+def test_the_explicit_target_is_never_evidence_by_itself() -> None:
+    """REQ-1628004. Mutant: treat the named ask as a candidate when it is not in the window."""
+    result = decide("ship the launcher", SHIP, MOVE, THIRD)
+    assert (result.accepted, result.detail) == (False, "no_relay_evidence")
+    assert [c["ask_id"] for c in result.candidates] == [MOVE["ask_id"], THIRD["ask_id"]]
+    assert decide("ship the launcher", SHIP).detail == "no_relay_evidence"  # no candidates
+
+
+@pytest.mark.parametrize("words", ["yes", "Yes.", "ok", "sure!", "approved", "no", "Yes, approved"])
+def test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim(
+    words: str,
+) -> None:
+    only = decide(words, SHIP, SHIP, shown=True)
+    assert (only.accepted, only.detail) == (True, None)
+    unseen = decide(words, SHIP, SHIP, shown=False)
+    assert (unseen.accepted, unseen.detail) == (False, "affirmation_unseen")
+    two = decide(words, SHIP, SHIP, MOVE, shown=True)
+    assert (two.accepted, two.detail) == (False, "affirmation_unseen")
+
+
+def test_words_that_only_start_with_an_affirmation_are_not_bare() -> None:
+    result = decide("yes but not now", SHIP, SHIP, shown=True)
+    assert (result.accepted, result.detail) == (False, "no_fit")
+
+
+def test_each_candidate_entry_has_exactly_the_five_keys_and_a_question_of_at_most_80() -> None:
+    result = decide("something else entirely", SHIP, SHIP, MOVE)
+    for entry, ask in zip(result.candidates, (SHIP, MOVE)):
+        assert set(entry) == {"ask_id", "code", "question", "fits", "relay_uuid"}
+        assert entry["ask_id"] == ask["ask_id"] and entry["code"] == ask["code"]
+        assert entry["question"] == ask["question"][:80] and len(entry["question"]) <= 80
+    assert [c["relay_uuid"] for c in result.candidates] == ["relay-1", "relay-2"]
+
+
+def test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix() -> None:
+    assert "<task-notification>" in dm.MACHINE_PREFIXES
+    assert "<task-notification>" not in detector.MACHINE_PREFIXES  # the sweep tuple is unchanged
+    text = "<task-notification><task-id>b1</task-id></task-notification>"
+    assert dm.refuse_machine_record(text) == "machine_record"
+    assert dm.refuse_machine_record("  \n" + text, ASK_A) == "machine_record"
+    assert dm.refuse_machine_record("a task notification is fine in words", ASK_A) is None
+
+
+def test_decision_match_keeps_its_base_import_set_so_it_stays_pure() -> None:
+    """Mutant: add ``import os`` (or any file, clock or Orca import) to decision_match.py."""
+    import ast
+
+    tree = ast.parse(Path(dm.__file__).read_text(encoding="utf-8"))
+    imported = set()
+    for node in ast.walk(tree):
+        if isinstance(node, ast.Import):
+            imported |= {a.name for a in node.names}
+        elif isinstance(node, ast.ImportFrom):
+            imported.add(node.module or "")
+    assert imported == {
+        "__future__",
+        "hashlib",
+        "re",
+        "dataclasses",
+        "typing",
+        "superclaude.cli.sweep.asks",
+    }
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log
new file mode 100644
index 000000000..10007c66b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log
@@ -0,0 +1,63 @@
+## Task 1 tests on the base code (before the change), 2026-12-22T22:06:20Z
+$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/asks/test_decision_matching.py -q --no-header -p no:cacheprovider --maxfail=100
+    result = decide("yes but not now", SHIP, SHIP, shown=True)
+             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+tests/asks/test_decision_matching.py:1355: in decide
+    return dm.relay_target(words, named, relayed(*asks), shown_verbatim=shown)
+           ^^^^^^^^^^^^^^^
+E   AttributeError: module 'superclaude.cli.asks.decision_match' has no attribute 'relay_target'
+_ test_each_candidate_entry_has_exactly_the_five_keys_and_a_question_of_at_most_80 _
+tests/asks/test_decision_matching.py:1519: in test_each_candidate_entry_has_exactly_the_five_keys_and_a_question_of_at_most_80
+    result = decide("something else entirely", SHIP, SHIP, MOVE)
+             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+tests/asks/test_decision_matching.py:1355: in decide
+    return dm.relay_target(words, named, relayed(*asks), shown_verbatim=shown)
+           ^^^^^^^^^^^^^^^
+E   AttributeError: module 'superclaude.cli.asks.decision_match' has no attribute 'relay_target'
+______ test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix _______
+tests/asks/test_decision_matching.py:1528: in test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix
+    assert "<task-notification>" in dm.MACHINE_PREFIXES
+E   AssertionError: assert '<task-notification>' in ('<system-reminder>', '<command-', '<local-command', 'Stop hook feedback', '[Request interrupted', 'Caveat:', ...)
+E    +  where ('<system-reminder>', '<command-', '<local-command', 'Stop hook feedback', '[Request interrupted', 'Caveat:', ...) = dm.MACHINE_PREFIXES
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+  /home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/ci_support/lanes.py:93: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1628
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/asks/test_decision_matching.py::test_the_label_parser_reads_the_flattened_question_of_q_8f5f00
+FAILED tests/asks/test_decision_matching.py::test_the_label_parser_gives_no_label_without_an_options_block_or_without_a_colon
+FAILED tests/asks/test_decision_matching.py::test_the_label_parser_drops_short_labels_and_affirmation_words
+FAILED tests/asks/test_decision_matching.py::test_a_non_empty_options_list_is_the_label_source_and_the_parser_is_not_used
+FAILED tests/asks/test_decision_matching.py::test_a_label_only_in_a_competitors_options_list_and_a_reply_fitting_both_is_several_fit
+FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301: Yes, move the priority block to the top-question0-True]
+FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[see 1301.-x issue-1301/y-True]
+FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301-see abc_1301 only-False]
+FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[abc_1301-issue-1301/tests-False]
+FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[\uff11\uff13\uff10\uff11-issue-1301/tests-False]
+FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301-\uff11\uff13\uff10\uff11 and issue-1301x-False]
+FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301-payload sha256=3f91301a77e0 here-False]
+FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[42-item 42 and issue-1301/y-False]
+FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301-issue-13010/y-False]
+FAILED tests/asks/test_decision_matching.py::test_the_owner_words_of_both_live_exchanges_fit_only_their_own_ask
+FAILED tests/asks/test_decision_matching.py::test_relay_target_accepts_only_when_the_named_ask_fits_and_no_other_candidate_does
+FAILED tests/asks/test_decision_matching.py::test_relay_target_refuses_several_fit_even_with_an_explicit_target
+FAILED tests/asks/test_decision_matching.py::test_a_closed_competitor_still_counts_because_competitors_are_status_agnostic
+FAILED tests/asks/test_decision_matching.py::test_a_competitor_without_a_code_still_counts
+FAILED tests/asks/test_decision_matching.py::test_relay_target_refuses_target_not_fit_when_only_another_candidate_fits
+FAILED tests/asks/test_decision_matching.py::test_relay_target_refuses_no_fit_when_no_candidate_fits
+FAILED tests/asks/test_decision_matching.py::test_relay_target_refuses_not_open_for_a_closed_or_codeless_named_ask
+FAILED tests/asks/test_decision_matching.py::test_the_explicit_target_is_never_evidence_by_itself
+FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[yes]
+FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[Yes.]
+FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[ok]
+FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[sure!]
+FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[approved]
+FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[no]
+FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[Yes, approved]
+FAILED tests/asks/test_decision_matching.py::test_words_that_only_start_with_an_affirmation_are_not_bare
+FAILED tests/asks/test_decision_matching.py::test_each_candidate_entry_has_exactly_the_five_keys_and_a_question_of_at_most_80
+FAILED tests/asks/test_decision_matching.py::test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix
+================== 33 failed, 115 passed, 1 warning in 2.67s ===================
+

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T22:03:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1628
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1628
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): Q2b ran on the Grep/Read floor: no dependents outside the touched files beyond those named in the AC.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
