"""Tests for the pure ask module (issue 1298, design section 3.1)."""

import ast
import json
from pathlib import Path

import pytest

from superclaude.cli.sweep import ask_format as af

ROOT = Path(__file__).resolve().parents[2]
MODULE = ROOT / "src" / "superclaude" / "cli" / "sweep" / "ask_format.py"
# owner switch D2: the file that holds the ask block prose (the recommended D2-a answer is the output style)
PROSE_FILE = ROOT / "src" / "superclaude" / "output-styles" / "pragmatic.md"


def block(**over):
    """A valid open-decision block; a value of None drops that line."""
    parts = {
        "question": "Which branch does the watcher trust for the approvers list?",
        "Category": "open-decision",
        "Context": "The watcher reads a protected list. The plan names two places the list can live.",
        "Options": [
            (
                "main",
                "the list is read from main, which anyone with merge rights can change",
            ),
            (
                "integration",
                "the list is read from integration, which is reviewed more often",
            ),
        ],
        "Recommend": "integration (Agent triage): reviewed more often and easier to roll back",
        "Risk": None,
        "Evidence": ".dev/issues/900/plan.md; https://example.com/x",
        "Complexity": None,
        "Prior answer": None,
    }
    parts.update(over)
    lines = [f"{af.MARKER} {parts['question']}"]
    for key in ("Category", "Context"):
        if parts[key] is not None:
            lines.append(f"{key}: {parts[key]}")
    if parts["Options"] is not None:
        lines.append("Options:")
        lines += [f"- {label}: {effect}" for label, effect in parts["Options"]]
    for key in ("Recommend", "Risk", "Evidence", "Complexity", "Prior answer"):
        if parts[key] is not None:
            lines.append(f"{key}: {parts[key]}")
    return "\n".join(lines) + "\n"


def ids(result):
    return [f.id for f in result.findings]


def chat(text):
    return af.check(text, source="chat")


# ---- one passing block per category ------------------------------------------------------------


def test_open_decision_block_is_valid():
    result = chat(block())
    assert result.result == "valid" and ids(result) == [] and result.blocks == 1


def test_fact_block_with_no_options_and_no_recommendation_is_valid():
    text = block(
        Category="fact",
        Options=None,
        Recommend=None,
        Context="I searched the repo and found no answer; it unblocks the plan.",
    )
    assert chat(text).result == "valid" and ids(chat(text)) == []


def test_prior_answer_block_is_valid():
    result = chat(
        block(
            Category="prior-answer",
            **{"Prior answer": "the owner's words on issue 900"},
        )
    )
    assert result.result == "valid" and ids(result) == []


def test_high_stakes_block_is_valid():
    result = chat(block(Category="high-stakes", Risk="none (read-only change)"))
    assert result.result == "valid" and ids(result) == []


def test_owner_only_block_is_valid():
    assert chat(block(Category="owner-only")).result == "valid"


def test_bare_marker_is_valid_with_only_the_legacy_flag():
    result = chat("DECISION NEEDED: go?\n")
    assert result.result == "valid" and ids(result) == ["legacy_marker"]
    assert (
        result.findings[0].hard is False
        and result.findings[0].text == "legacy marker, no fields"
    )


# ---- one failing case for each hard check -------------------------------------------------------


@pytest.mark.parametrize(
    "check_id, text",
    [
        ("T1", block(question="Go now")),
        ("T2", block(Recommend=None)),
        ("T3", block(Category="maybe")),
        ("T4", block(Options=[("main", "the list is read from main")])),
        ("T5", block(Recommend="elsewhere (Agent triage): not an option")),
        ("T6", block(Evidence="nothing to cite")),
        ("T7", block(Context="x" * (af.LIMITS["T7_context_chars"] + 1))),
        ("T9", block(Category="high-stakes")),
        ("T10", block(Category="prior-answer", **{"Prior answer": "none"})),
    ],
)
def test_each_hard_check_fails_its_case(check_id, text):
    result = chat(text)
    assert result.result == "invalid"
    assert check_id in ids(result)
    assert next(f for f in result.findings if f.id == check_id).hard is True


def test_t1_counts_the_words_after_the_marker():
    assert "T1" not in ids(chat(block(question="Which branch now")))


def test_t2_reports_an_absent_category_and_t3_stays_quiet():
    found = ids(chat(block(Category=None)))
    assert "T2" in found and "T3" not in found


def test_t2_duplicate_key():
    text = block() + "Context: a second context line\n"
    assert "T2" in ids(chat(text))


def test_t4_duplicate_option_label():
    text = block(
        Options=[
            ("main", "the list is read from main today"),
            ("main", "the list is read from main again"),
        ]
    )
    assert "T4" in ids(chat(text))


def test_t4_effect_needs_three_words():
    text = block(
        Options=[
            ("main", "read it"),
            ("integration", "the list is read from integration"),
        ]
    )
    assert "T4" in ids(chat(text))


def test_t5_accepts_none_with_a_reason_and_rejects_an_unknown_authority():
    assert "T5" not in ids(chat(block(Recommend="none (no source supports a pick)")))
    assert "T5" in ids(
        chat(block(Recommend="integration (my hunch): reviewed more often"))
    )


def test_t6_accepts_none_with_a_reason_and_an_https_link():
    assert "T6" not in ids(
        chat(block(Evidence="none (searched the repo, nothing found)"))
    )
    assert "T6" not in ids(chat(block(Evidence="https://example.com")))


def test_t7_rejects_an_empty_context():
    assert "T7" in ids(chat(block(Context="")))


# ---- soft checks ---------------------------------------------------------------------------------


def test_t8_flags_an_unexplained_internal_code_and_accepts_an_explained_one():
    assert "T8" in ids(
        chat(
            block(
                Context="Decision D1 is open and the plan waits on it for the next step."
            )
        )
    )
    assert "T8" not in ids(
        chat(
            block(
                Context="Decision D1 (where the address is written) is open and the plan waits on it."
            )
        )
    )
    assert (
        chat(
            block(
                Context="Decision D1 is open and the plan waits on it for the next step."
            )
        ).result
        == "valid"
    )


def test_w1_flags_an_earlier_block_that_is_not_last():
    result = chat(block() + "\n" + block())
    assert "W1" in ids(result) and result.blocks == 2 and result.result == "valid"


def test_w2_flags_two_blocks_in_one_file():
    result = af.check(
        "---\nask_format: 1\n---\n## In plain words\n" + block() + "\n" + block(),
        source="write",
    )
    assert "W2" in ids(result) and "W1" not in ids(result)


def test_w3_and_w5_for_ask_user():
    two = json.dumps(
        {
            "questions": [
                {
                    "question": "Pick one now?",
                    "options": [
                        {"label": "A", "description": "do a thing now"},
                        {"label": "B", "description": "do the other thing"},
                    ],
                },
                {
                    "question": "And this one?",
                    "options": [
                        {"label": "C (Recommended)", "description": "do it now"},
                        {"label": "D", "description": "do not"},
                    ],
                },
            ]
        }
    )
    result = af.check(two, source="ask-user")
    assert (
        "W3" in ids(result)
        and "W5" in ids(result)
        and result.result == "valid"
        and result.blocks == 2
    )


def test_ask_user_with_a_recommended_label_has_no_findings():
    one = json.dumps(
        {
            "questions": [
                {
                    "question": "Pick one now?",
                    "options": [
                        {"label": "A (Recommended)", "description": "do a thing now"},
                        {"label": "B", "description": "do the other thing"},
                    ],
                }
            ]
        }
    )
    assert af.check(one, source="ask-user").findings == ()


def test_ask_user_with_bad_json_is_unavailable():
    assert af.check("not json", source="ask-user").result == "unavailable"


def test_w4_flags_a_key_outside_the_format_after_the_first_known_key():
    assert "W4" in ids(chat(block() + "Mood: hopeful\n"))


def test_w4_flags_a_key_outside_the_format_before_the_first_known_key():
    # the stray line must not pad a one-word question past the T1 word count
    text = block(question="Go?").replace("\n", "\nMood: happy\n", 1)
    result = chat(text)
    assert "W4" in ids(result) and "T1" in ids(result)
    assert af.parse(text)["question"] == "Go?"


def test_w6_flags_an_opted_in_file_without_the_plain_words_section():
    text = "---\nask_format: 1\n---\n" + block()
    assert "W6" in ids(af.check(text, source="write"))
    assert "W6" not in ids(
        af.check(
            "---\nask_format: 1\n---\n## In plain words\nBackground: x\n" + block(),
            source="write",
        )
    )


def test_file_blocks_are_read_outside_the_frontmatter():
    assert (
        af.check(
            "---\nask_format: 1\n---\n## In plain words\n" + block(), source="write"
        ).blocks
        == 1
    )


def test_bash_source_reads_the_question_argument():
    command = 'orca orchestration ask --from x --question "DECISION NEEDED: Approve the plan now?"'
    result = af.check(command, source="bash")
    assert result.blocks == 1 and ids(result) == ["legacy_marker"]
    assert af.check("echo hello", source="bash").blocks == 0


def test_bash_source_flags_an_unreadable_question():
    result = af.check('orca orchestration ask --question "$(cat x) now"', source="bash")
    assert "unparsed" in ids(result)


# ---- parse ----------------------------------------------------------------------------------------


def test_parse_returns_every_field_for_a_full_block():
    text = (
        block(
            Category="high-stakes",
            Risk="a wrong pick publishes the list",
            Complexity="deep",
            **{"Prior answer": "none"},
        )
        + "Decide: later\nDeadline: friday\n"
    )
    got = af.parse(text)
    assert (
        got["question"] == "Which branch does the watcher trust for the approvers list?"
    )
    assert got["category"] == "high-stakes" and got["complexity"] == "deep"
    assert got["context"].startswith("The watcher reads")
    assert [o["label"] for o in got["options"]] == ["main", "integration"]
    assert got["options"][0]["effect"].startswith("the list is read from main")
    assert got["recommend"] == {
        "label": "integration",
        "authority": "Agent triage",
        "reason": "reviewed more often and easier to roll back",
    }
    assert (
        got["risk"] == "a wrong pick publishes the list"
        and got["prior_answer"] == "none"
    )
    assert got["evidence"] == [".dev/issues/900/plan.md", "https://example.com/x"]
    assert got["reserved"] == {"Decide": "later", "Deadline": "friday"}


def test_parse_of_text_with_no_fields_has_no_category_and_no_evidence():
    got = af.parse("just a sentence")
    assert (
        got["category"] is None
        and got["evidence"] == []
        and got["options"] == []
        and got["reserved"] == {}
    )
    assert got["recommend"] is None and got["risk"] is None


def test_parse_reads_a_recommend_of_none():
    got = af.parse(block(Recommend="none (no source supports a pick)"))
    assert got["recommend"] == {
        "label": "none",
        "authority": None,
        "reason": "no source supports a pick",
    }


# ---- read_question_arg -----------------------------------------------------------------------------


def test_read_question_arg_keeps_inner_double_quotes():
    command = 'orca orchestration ask --from x --question "Say \\"owner words\\" now" --timeout 5'
    assert af.read_question_arg(command) == ('Say "owner words" now', False)


def test_read_question_arg_keeps_an_apostrophe_written_as_quote_backslash_quote_quote():
    command = "orca orchestration ask --question 'it'\\''s fine to go' --from x"
    assert af.read_question_arg(command) == ("it's fine to go", False)


def test_read_question_arg_flags_an_unbalanced_quote():
    value, unparsed = af.read_question_arg(
        'orca orchestration ask --question "no closing quote --from x'
    )
    assert unparsed is True


def test_read_question_arg_flags_a_substitution_and_runs_nothing(tmp_path):
    marker = tmp_path / "ran"
    command = (
        f'orca orchestration ask --question "$(touch {marker}) approve it" --from x'
    )
    value, unparsed = af.read_question_arg(command)
    assert unparsed is True and not marker.exists()


def test_read_question_arg_without_the_flag():
    assert af.read_question_arg("echo hi") == (None, False)
    assert af.read_question_arg("orca orchestration ask --question=Approve-now") == (
        "Approve-now",
        False,
    )


# ---- blocks, marker_lines, file_opt_in -------------------------------------------------------------------


def test_blocks_run_to_the_next_marker_and_skip_fenced_markers():
    text = "intro\nDECISION NEEDED: first one here\nCategory: fact\nDECISION NEEDED: second one here\n```\nDECISION NEEDED: inside a fence\n```\n"
    got = af.blocks(text)
    assert (
        len(got) == 2
        and got[0].endswith("Category: fact")
        and "inside a fence" in got[1]
    )


def test_marker_lines_relays_when_the_fence_count_is_odd():
    assert af.marker_lines(["```\nDECISION NEEDED: still counted\n"]) == [
        (0, 1, "still counted")
    ]


def test_file_opt_in_reads_the_leading_frontmatter_only():
    assert af.file_opt_in("---\nask_format: 1\n---\nbody") == "1"
    assert af.file_opt_in("\ufeff\n---\nask_format: 2\n---\nbody") == "2"
    assert af.file_opt_in("body\n---\nask_format: 1\n---\n") is None
    assert af.file_opt_in("---\nname: x\n---\nask_format: 1\n") is None


# ---- refusal text, constants, import rule ------------------------------------------------------------------


def test_refusal_text_starts_with_the_prefix_and_carries_the_template():
    text = af.refusal_text(chat(block(Recommend=None)).findings)
    assert (
        text.startswith("ask-format:")
        and af.BLOCK_TEMPLATE in text
        and text.endswith("Keep the same first line.")
    )
    assert "T2" in text


def test_block_template_names_every_key_and_category():
    for key in af.BLOCK_KEYS:
        assert f"{key}:" in af.BLOCK_TEMPLATE
    for category in af.CATEGORIES:
        assert category in af.BLOCK_TEMPLATE


def test_every_finding_id_has_plain_words():
    for fid in [
        "T1",
        "T2",
        "T3",
        "T4",
        "T5",
        "T6",
        "T7",
        "T8",
        "T9",
        "T10",
        "W1",
        "W2",
        "W3",
        "W4",
        "W5",
        "W6",
    ]:
        assert af.QUALITY_TEXT[fid]


def test_authority_labels_equal_the_issue_standard_sentence():
    line = next(
        ln
        for ln in (ROOT / "src/superclaude/core/ISSUE-STANDARD.md")
        .read_text()
        .splitlines()
        if "Only Owner answer" in ln
    )
    positions = [line.index(label) for label in af.AUTHORITY_LABELS]
    assert positions == sorted(positions) and len(af.AUTHORITY_LABELS) == 7


def test_marker_matches_the_sweep_marker():
    from superclaude.cli.sweep import asks

    assert af.MARKER == asks.MARKER == "DECISION NEEDED:"


def test_module_imports_only_the_standard_library_names_it_may_use():
    tree = ast.parse(MODULE.read_text())
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {a.name for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            names.add(node.module or "")
    assert names <= {
        "json",
        "re",
        "shlex",
        "dataclasses",
        "collections.abc",
        "typing",
    }, names
    assert not names & {"os", "subprocess", "click", "shutil"}


# ---- the prose and the module name the same tokens (design section 6, FR-062) --------------------------


def _prose_lines():
    """The four labelled lines between the comment pair, as {label: [tokens in order]}."""
    text = PROSE_FILE.read_text(encoding="utf-8")
    assert text.count("<!-- ask-format:begin -->") == 1
    assert text.count("<!-- ask-format:end -->") == 1
    between = text.split("<!-- ask-format:begin -->", 1)[1].split(
        "<!-- ask-format:end -->", 1
    )[0]
    found = {}
    for label in (
        "Keys:",
        "Categories:",
        "Authority labels:",
        "Reserved for issues 917 and 989:",
    ):
        line = next(ln for ln in between.splitlines() if ln.startswith(label))
        found[label] = [t.strip() for t in line[len(label) :].split(",")]
    return found


def test_the_prose_names_the_same_keys_categories_labels_and_reserved_keys_as_the_module():
    found = _prose_lines()
    assert found["Keys:"] == list(af.BLOCK_KEYS)
    assert found["Categories:"] == list(af.CATEGORIES)
    assert found["Authority labels:"] == list(af.AUTHORITY_LABELS)
    assert found["Reserved for issues 917 and 989:"] == list(af.RESERVED_KEYS)


def test_every_soft_check_has_a_stored_name_with_the_same_plain_words():
    """The sweep stores a soft check under its name (`W3` as `multi_question`); the words are the same."""
    assert set(af.FINDING_NAMES) == {"W1", "W2", "W3", "W4", "W5", "W6"}
    for fid, name in af.FINDING_NAMES.items():
        assert af.QUALITY_TEXT[name] == af.QUALITY_TEXT[fid]
