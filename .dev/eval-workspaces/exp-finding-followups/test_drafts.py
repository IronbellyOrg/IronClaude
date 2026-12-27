"""Tests of drafts.py (issue 1674, part 4): made-up findings and answer rows, no network, no model."""

import copy
import hashlib

import drafts
import pytest
import schema

WORDS = drafts.serious_words()
CALM = "src/a.py:30 the name is unclear"
LOSS = "src/a.py:30 a retry can cause data loss here"


def finding(number, text, path="src/a.py", lines="30", package="pA", task="T1"):
    return schema.make_row(
        "finding", id=f"{package}/{task}:{number}", package=package, task=task, line=number, grade="note",
        text=text, path_raw=path, path=path, lines=lines,
    )


def row(found, final, stage="1", **more):
    more.setdefault("answer", final)
    return schema.make_row("answer", finding_id=found["id"], stage=stage, final_answer=final, **more)


# --- Task 5: the serious rule ----------------------------------------------


def marked(text, final="put off", **more):
    """The row of one finding with this text after the serious rule."""
    found = finding(1, text)
    return drafts.apply_serious([row(found, final, reason="later", **more)], [found], WORDS)[0]


@pytest.mark.parametrize("final", ["put off", "refuted"])
def test_a_serious_finding_is_never_put_off_or_refuted(final):
    got = marked(LOSS, final, proof="passed")
    assert (got["serious_list"], got["answer"]) == ("yes", final)
    assert (got["final_answer"], got["reason"]) == ("needs a decision", "serious: later")


def test_the_mark_of_the_model_raises_too():
    got = marked(CALM, serious_model="yes")
    assert (got["serious_list"], got["final_answer"], got["reason"]) == ("", "needs a decision", "serious: later")
    calm = marked(CALM)
    assert (calm["serious_list"], calm["final_answer"], calm["reason"]) == ("", "put off", "later")


@pytest.mark.parametrize("text, listed", [
    ("the hint is lost on the reader", ""),
    ("a retry has lost  data", "yes"),
    ("the wording changed", ""),
    ("see src/a.py:30 and secrets.py:3 for the name", ""),
    ("the file is deleted too early", "yes"),
    ("a security hole", "yes"),
    ("the name is unclear ac=crash-case", ""),
    ("the tool (crashes) at once", "yes"),
    ("the un_secret name is unclear", ""),
])
def test_a_listed_word_counts_only_at_the_start_of_a_word(text, listed):
    got = marked(text)
    assert got["serious_list"] == listed
    assert got["final_answer"] == ("needs a decision" if listed else "put off")


@pytest.mark.parametrize("kind, final", [
    ("before-landing", "needs a decision"), ("after-landing", "fixed"), ("code-removed", "fixed"),
])
def test_a_serious_fixed_row_stands_only_with_a_fix_after_landing(kind, final):
    got = marked(LOSS, "fixed", fix_kind=kind)
    assert (got["final_answer"], got["reason"]) == (final, "later" if final == "fixed" else "serious: later")


def test_no_serious_row_is_put_off_or_unanswered_and_a_second_run_changes_nothing():
    finals = ("fixed", "refuted", "put off", "needs a decision", "unanswered")
    found = [finding(n + 1, CALM if n % 2 else LOSS) for n in range(10)]  # each answer once serious, once not
    rows = [row(each, finals[n // 2], reason="old", fix_kind="before-landing") for n, each in enumerate(found)]
    rows = drafts.apply_serious(rows, found, WORDS)
    for n, got in enumerate(rows):
        old = finals[n // 2]
        if n % 2:
            assert (got["serious_list"], got["final_answer"], got["reason"]) == ("", old, "old")
        else:
            assert (got["serious_list"], got["final_answer"], got["answer"]) == ("yes", "needs a decision", old)
            assert got["reason"] == ("old" if old == "needs a decision" else "serious: old")
    assert drafts.apply_serious(copy.deepcopy(rows), found, WORDS) == rows


def test_decision_first_lists_the_serious_rows_first():
    found = [finding(10, CALM), finding(30, LOSS), finding(9, CALM), finding(3, CALM)]
    rows = [row(each, "needs a decision") for each in found[:3]] + [row(found[3], "fixed")]
    rows[1]["serious_list"] = "yes"
    assert [each["finding_id"] for each in drafts.decision_first(rows)] == ["pA/T1:30", "pA/T1:9", "pA/T1:10"]


def test_the_word_list_has_25_entries():
    assert len(WORDS) == 25 and "lost data" in WORDS and "lost" not in WORDS


# --- Task 6: findings about one problem -------------------------------------


def note(number, words, final="put off", stage="1", package="pA", path="src/a.py", cite="src/a.py:30", **more):
    """One finding with its answer row: (finding, row)."""
    found = finding(number, f"{cite} {words}", path=path, package=package)
    return found, row(found, final, stage=stage, **more)


def joined(*notes, flip=False):
    rows = [each[1] for each in notes]
    return drafts.join(rows[::-1] if flip else rows, [each[0] for each in notes])


def ids(groups):
    return [group["source_ids"] for group in groups]


def test_half_of_the_words_on_one_path_is_one_problem():
    first, second = note(1, "alpha bravo charlie"), note(2, "alpha bravo delta")
    groups, recorded = joined(first, second)
    assert recorded == [] and groups == [{
        "group_id": "pA/T1:1", "stage": "1", "package": "pA", "source_ids": ["pA/T1:1", "pA/T1:2"], "not_rated": [],
    }]
    assert first[1]["group_id"] == second[1]["group_id"] == "pA/T1:1"
    assert len(joined(note(1, "alpha bravo charlie"), note(2, "alpha bravo delta", path="src/b.py"))[0]) == 2
    assert len(joined(note(1, "alpha bravo charlie"), note(2, "alpha delta echo"))[0]) == 2
    assert len(joined(note(1, "a b"), note(2, "a b"))[0]) == 2


CITE, SECOND, AC = "source/alpha/module.py:30", "library/helper/shared.py:7", "ac=first-second-third"


def test_the_same_path_and_line_alone_never_joins():
    def two(cite=CITE, second=SECOND, ac=AC):
        return [
            note(number, f"{second} {ac} {word}", cite=cite, path="source/alpha/module.py")
            for number, word in ((1, "echo"), (2, "kilo"))
        ]

    assert len(joined(*two())[0]) == 2
    for left_in in ({"cite": CITE[:-3]}, {"second": SECOND[:-2]}, {"ac": AC[3:]}):  # as plain words, not removed
        assert len(joined(*two(**left_in))[0]) == 1


def test_a_same_as_mark_joins_only_inside_one_package():
    inside = joined(note(1, "alpha bravo"), note(2, "kilo lima", path="src/b.py", same_as="pA/T1:1"))
    assert ids(inside[0]) == [["pA/T1:1", "pA/T1:2"]]
    marked_first = joined(note(1, "alpha bravo", same_as="pA/T1:2"), note(2, "kilo lima", path="src/b.py"))
    assert ids(marked_first[0]) == [["pA/T1:1", "pA/T1:2"]]
    across = joined(note(1, "alpha bravo"), note(2, "kilo lima", path="src/b.py", package="pB", same_as="pA/T1:1"))
    assert ids(across[0]) == [["pA/T1:1"], ["pB/T1:2"]]


def test_a_row_joins_only_a_group_it_matches_in_full():
    chain = [note(1, "alpha bravo charlie"), note(2, "bravo charlie delta"), note(3, "charlie delta echo")]
    assert ids(joined(*chain)[0]) == [["pA/T1:1", "pA/T1:2"], ["pA/T1:3"]]


def test_put_off_and_needs_a_decision_join():
    groups, _ = joined(note(1, "alpha bravo charlie"), note(2, "alpha bravo delta", final="needs a decision"))
    assert ids(groups) == [["pA/T1:1", "pA/T1:2"]]


def test_a_later_stage_never_moves_a_closed_group():
    base = note(1, "alpha bravo charlie delta")
    late = note(2, "alpha bravo charlie echo", stage="2")
    other = note(3, "alpha bravo delta foxtrot", stage="2")
    assert drafts.same_problem(base, other) and not drafts.same_problem(late, other)
    groups, _ = joined(other, late, base)
    assert len(groups) == len(joined(note(1, "alpha bravo charlie delta"))[0]) == 1
    assert groups[0]["source_ids"] == ["pA/T1:1", "pA/T1:2", "pA/T1:3"]
    assert (groups[0]["stage"], groups[0]["not_rated"]) == ("1", ["pA/T1:2", "pA/T1:3"])
    assert late[1]["group_id"] == other[1]["group_id"] == "pA/T1:1"


def test_a_closed_group_is_tried_before_an_open_one():
    base = note(1, "alpha bravo charlie delta")
    opened = note(2, "alpha bravo golf hotel india", stage="2")
    both = note(3, "alpha bravo charlie delta golf hotel india", stage="2")
    assert drafts.same_problem(base, both) and drafts.same_problem(opened, both)
    assert not drafts.same_problem(base, opened)
    groups, _ = joined(base, opened, both)
    assert ids(groups) == [["pA/T1:1", "pA/T1:3"], ["pA/T1:2"]]
    assert [group["not_rated"] for group in groups] == [["pA/T1:3"], []]


def test_the_order_of_the_rows_does_not_matter():
    def notes():
        return [
            note(1, "alpha bravo charlie", package="pB"), note(5, "alpha bravo delta"),
            note(7, "kilo lima mike november"), note(2, "kilo lima mike oscar", stage="2"),
        ]

    groups = joined(*notes())[0]
    assert groups == joined(*notes(), flip=True)[0]
    assert [(group["group_id"], group["package"]) for group in groups] == [("pA/T1:5", "pA"), ("pA/T1:7", "pA")]
    assert ids(groups) == [["pA/T1:5", "pB/T1:1"], ["pA/T1:7", "pA/T1:2"]]


def test_a_problem_with_a_recorded_issue_gets_no_group():
    known, fresh = note(1, "alpha bravo charlie", issue_number="7"), note(2, "alpha bravo delta")
    groups, recorded = joined(known, fresh)
    assert groups == []
    assert [(entry["issue_number"], entry["source_ids"]) for entry in recorded] == [("7", ["pA/T1:1", "pA/T1:2"])]
    twice = [note(1, "alpha bravo charlie", issue_number="7"), note(2, "alpha bravo delta", issue_number="7")]
    groups, recorded = joined(*twice)
    assert (groups, len(recorded), drafts.recorded_count([each[1] for each in twice])) == ([], 1, 2)
    done = [note(n, "alpha bravo charlie", final=final) for n, final in enumerate(("fixed", "refuted", "unanswered"))]
    assert joined(*done) == ([], [])


def test_only_a_rated_put_off_row_records_a_problem():
    raised = note(1, "alpha bravo charlie", final="needs a decision", answer="put off", issue_number="7")
    groups, recorded = joined(raised)
    assert (len(groups), recorded, drafts.recorded_count([raised[1]])) == (1, [], 0)
    base, late = note(1, "alpha bravo charlie delta"), note(2, "alpha bravo charlie echo", stage="2", issue_number="7")
    groups, recorded = joined(base, late)
    assert (ids(groups), recorded, drafts.recorded_count([base[1], late[1]])) == ([["pA/T1:1", "pA/T1:2"]], [], 1)
    known, after = note(1, "alpha bravo charlie delta", issue_number="7"), note(2, "alpha bravo charlie echo", stage="2")
    groups, recorded = joined(known, after)
    assert groups == []
    assert [(entry["source_ids"], entry["not_rated"]) for entry in recorded] == [(["pA/T1:1", "pA/T1:2"], ["pA/T1:2"])]
    three = [
        note(1, "alpha bravo charlie", final="needs a decision", answer="put off", issue_number="5"),
        note(2, "alpha bravo charlie", issue_number="7"), note(3, "alpha bravo charlie", issue_number="9"),
    ]
    assert [entry["issue_number"] for entry in joined(*three, flip=True)[1]] == ["7"]


# --- Task 7: one scanned draft file per problem ------------------------------

TOKEN = "gh" + "p_" + "a1B2" * 6  # made up, and put together here so that no file holds a token-shaped text
KEY_HEADER = "-" * 5 + "BEGIN RSA PRIVATE " + "KEY" + "-" * 5
QUOTE = "return compute(the_value, with_care)"


def fine(path):
    return 0, "comment scan: ok"


def scanner(*answers):
    """A made-up scanner that gives these answers, one per scan."""
    left = list(answers)
    return lambda path: left.pop(0)


def wrote(out, *notes, scan=fine):
    """(draft rows, stats, groups) of the notes, with the draft files written to `out`."""
    rows, findings = [each[1] for each in notes], [each[0] for each in notes]
    groups, _ = drafts.join(rows, findings)
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)


def draft_id(found):
    return "D-" + hashlib.sha256(found["id"].encode()).hexdigest()[:12]


def names(out):
    return sorted(path.name for path in out.iterdir())


def test_one_draft_file_per_problem(tmp_path):
    first = note(1, "alpha bravo charlie", final="needs a decision", problem="P one", consequence="C one", quote="q 1")
    second = note(
        2, "alpha bravo delta", problem="the second problem", consequence="C two", quote=QUOTE, quote_path="src/b.py",
    )
    apart = note(3, "kilo lima mike", consequence="C three", quote=QUOTE)
    out = tmp_path / "deep" / "drafts"
    made, stats, _ = wrote(out, first, second, apart)
    assert stats == {"drafts": 2, "first_hits": 0, "blocked": 0}
    assert names(out) == sorted(f"{draft_id(each[0])}.md" for each in (first, apart))
    assert (out / f"{draft_id(first[0])}.md").read_text(encoding="utf-8") == (
        "# the second problem\n\nProblem: the second problem\nConsequence: C two\n"
        f"Evidence: src/a.py:30 quoted from src/b.py: {QUOTE}\nSources:\n- pA/T1:1\n- pA/T1:2\n"
    )
    assert second[0]["line"] == 2  # the line of the notes file, which is not the cited line 30
    assert made[0] == schema.make_row(
        "draft", draft_id=draft_id(first[0]), stage="1", package="pA", source_ids="pA/T1:1 pA/T1:2",
        title="the second problem", problem="the second problem", consequence="C two", path="src/a.py", line="30",
        quote=f"quoted from src/b.py: {QUOTE}", scan="clean",
    )
    assert (made[1]["title"], made[1]["problem"], made[1]["owner"], made[1]["due"]) == (apart[0]["text"], "", "", "")
    again, _, _ = wrote(out, first, second, apart)
    assert again == made and len(names(out)) == 2


def test_a_later_stage_row_does_not_change_a_draft(tmp_path):
    def base():
        return note(1, "alpha bravo charlie delta", problem="P", consequence="C", quote=QUOTE)

    late = note(2, "alpha bravo charlie echo", stage="2", problem="late", consequence="late", quote="late")
    alone, _, _ = wrote(tmp_path / "a", base())
    both, _, groups = wrote(tmp_path / "b", base(), late)
    name = f"{alone[0]['draft_id']}.md"
    assert (tmp_path / "a" / name).read_bytes() == (tmp_path / "b" / name).read_bytes()
    assert names(tmp_path / "b") == [name] and groups[0]["not_rated"] == ["pA/T1:2"]
    assert (alone[0]["source_ids"], both[0]["source_ids"]) == ("pA/T1:1", "pA/T1:1 pA/T1:2")


def test_a_token_is_masked_in_the_file_and_in_the_row(tmp_path):
    found = note(1, "alpha bravo", problem="P", consequence="C", quote=f"key = {TOKEN}", quote_path="src/a.py")
    made, _, _ = wrote(tmp_path, found)
    text = (tmp_path / f"{made[0]['draft_id']}.md").read_text(encoding="utf-8")
    assert TOKEN not in text and not any(TOKEN in value for value in made[0].values())
    assert "Evidence: src/a.py:30 quoted from src/a.py: key = " in text


def test_a_key_header_in_the_title_does_not_swallow_the_rest(tmp_path):
    found = note(1, "alpha bravo", problem=f"{KEY_HEADER} was pasted", consequence="C", quote=QUOTE, quote_path="src/a.py")
    made, _, _ = wrote(tmp_path, found)
    text = (tmp_path / f"{made[0]['draft_id']}.md").read_text(encoding="utf-8")
    assert KEY_HEADER not in text
    assert f"Consequence: C\nEvidence: src/a.py:30 quoted from src/a.py: {QUOTE}\nSources:\n- pA/T1:1\n" in text


@pytest.mark.parametrize("in_problem", [True, False])
def test_a_token_is_masked_before_the_title_is_cut(tmp_path, in_problem):
    if in_problem:
        found = note(1, "alpha bravo", problem="a" * 58 + " " + TOKEN, quote=QUOTE)
        assert found[1]["problem"].index(TOKEN) == 59
    else:
        found = note(1, "a" * 46 + " " + TOKEN, quote=QUOTE)
        assert found[0]["text"].index(TOKEN) == 59
    made, _, _ = wrote(tmp_path, found)
    text = (tmp_path / f"{made[0]['draft_id']}.md").read_text(encoding="utf-8")
    assert TOKEN[:10] not in text and not any(TOKEN[:10] in value for value in made[0].values())
    assert len(made[0]["title"]) == 80


@pytest.mark.parametrize("quote_path, quote, source", [
    ("src/a.py", QUOTE, "src/a.py"),
    ("src/other.py", QUOTE, "src/other.py"),
    ("made/up.py", "src/a.py:30 alpha bravo", "finding pA/T1:1"),  # a quote from the finding's own text names no file
])
def test_a_clean_draft_names_where_its_quote_was_checked(tmp_path, quote_path, quote, source):
    made, _, _ = wrote(tmp_path, note(1, "alpha bravo", problem="P", consequence="C", quote=quote, quote_path=quote_path))
    text = (tmp_path / f"{made[0]['draft_id']}.md").read_text(encoding="utf-8")
    assert (made[0]["quote"], made[0]["path"], made[0]["line"]) == (f"quoted from {source}: {quote}", "src/a.py", "30")
    assert f"Evidence: src/a.py:30 quoted from {source}: {quote}\n" in text
    assert "made/up.py" not in text and "made/up.py" not in made[0]["quote"]


@pytest.mark.parametrize("quote_path, quote, pointer", [
    ("src/a.py", QUOTE, "see src/a.py"),
    ("src/other.py", QUOTE, "see src/other.py"),
    ("src/a.py", "src/a.py:30 alpha bravo", "see finding pA/T1:1"),
])
def test_a_first_scan_hit_gives_a_pointer_instead_of_the_quote(tmp_path, quote_path, quote, pointer):
    found = note(1, "alpha bravo", problem="P", consequence="C", quote=quote, quote_path=quote_path)
    hit = (1, "comment scan: secret-like text (assignment)")
    made, stats, _ = wrote(tmp_path, found, scan=scanner(hit, (0, "comment scan: ok")))
    text = (tmp_path / f"{made[0]['draft_id']}.md").read_text(encoding="utf-8")
    assert (made[0]["quote"], made[0]["scan"]) == (pointer, "shortened")
    assert f"Evidence: src/a.py:30 {pointer}\n" in text and QUOTE not in text
    assert stats == {"drafts": 1, "first_hits": 1, "blocked": 0}


def test_a_second_scan_hit_blocks_the_draft(tmp_path, capsys):
    found = note(1, "alpha bravo", problem="P is here", consequence="C is here", quote=QUOTE, quote_path="src/a.py")
    hits = [(1, f"comment scan: secret-like text ({kind})") for kind in ("assignment", "bearer")]
    made, stats, _ = wrote(tmp_path, found, scan=scanner(*hits))
    name = draft_id(found[0])
    assert names(tmp_path) == [] and stats == {"drafts": 0, "first_hits": 1, "blocked": 1}
    assert made == [schema.make_row(
        "draft", draft_id=name, stage="1", package="pA", source_ids="pA/T1:1", path="src/a.py", line="30", scan="blocked",
    )]
    assert capsys.readouterr().out.splitlines() == [
        f"{name}: comment scan: secret-like text (assignment)", f"{name}: comment scan: secret-like text (bearer)",
    ]


@pytest.mark.parametrize("codes", [(2,), (-9,), (1, 2)])
def test_a_scan_that_cannot_run_stops_everything(tmp_path, codes):
    found = note(1, "alpha bravo", problem="P", quote=QUOTE)
    with pytest.raises(RuntimeError):
        wrote(tmp_path, found, scan=scanner(*((code, "comment scan: a line") for code in codes)))
    assert names(tmp_path) == []


HIT = (1, "comment scan: secret-like text (assignment)")


@pytest.mark.parametrize("case", ["blocked", "scan error", "decision", "recorded", "id changed"])
def test_a_rerun_leaves_only_the_drafts_of_this_run(tmp_path, case):
    """A draft of an earlier call never outlives a call that no longer writes it."""
    def one(**more):
        return note(1, "alpha bravo charlie", problem="P", consequence="C", quote=QUOTE, **more)

    two, near = note(3, "kilo lima mike", problem="P", quote=QUOTE), note(2, "alpha bravo delta", problem="P", quote=QUOTE)
    first = (one(), near, two) if case == "id changed" else (one(), two)
    wrote(tmp_path, *first)
    kept = f"{draft_id(two[0])}.md"
    assert names(tmp_path) == sorted([f"{draft_id(one()[0])}.md", kept])
    for name in ("notes.txt", "D-readme.md", "D-000000000000.md.part"):
        (tmp_path / name).write_text("x", encoding="utf-8")
    others = ["D-readme.md", "notes.txt"]
    if case == "blocked":
        made, _, _ = wrote(tmp_path, one(), two, scan=scanner(HIT, HIT, (0, "ok")))
        assert made[0]["scan"] == "blocked" and names(tmp_path) == sorted([kept, *others])
    elif case == "scan error":
        with pytest.raises(RuntimeError):
            wrote(tmp_path, one(), two, scan=scanner((2, "x")))
        assert names(tmp_path) == others
    elif case == "decision":
        wrote(tmp_path, one(final="needs a decision"), two)
        assert names(tmp_path) == sorted([kept, *others])
    elif case == "recorded":
        wrote(tmp_path, one(issue_number="7"), two)
        assert names(tmp_path) == sorted([kept, *others])
    else:
        wrote(tmp_path, one(final="fixed"), near, two)
        assert names(tmp_path) == sorted([f"{draft_id(near[0])}.md", kept, *others])


def test_the_real_scan_passes_a_harmless_draft(tmp_path):
    made, stats, _ = wrote(tmp_path, note(1, "alpha bravo", problem="P", consequence="C", quote=QUOTE), scan=drafts.run_scan)
    assert made[0]["scan"] == "clean" and names(tmp_path) == [f"{made[0]['draft_id']}.md"]
    assert drafts.run_scan(tmp_path / "no-such-file.md")[0] == 2


def test_a_link_at_a_draft_part_name_is_never_written_through(tmp_path):
    victim, out = tmp_path / "victim", tmp_path / "out"
    victim.write_text("mine", encoding="utf-8")
    out.mkdir()
    found = note(1, "alpha bravo charlie", problem="P", consequence="C", quote=QUOTE)
    (out / f"{draft_id(found[0])}.md.part").symlink_to(victim)
    made, _, _ = wrote(out, found)
    assert victim.read_text(encoding="utf-8") == "mine" and len(made) == 1
    assert names(out) == [f"{made[0]['draft_id']}.md"] and not (out / names(out)[0]).is_symlink()


def test_a_problem_without_a_put_off_source_gets_no_draft(tmp_path):
    waiting = note(1, "alpha bravo charlie delta", final="needs a decision", problem="P", quote=QUOTE)
    late = note(2, "alpha bravo charlie echo", stage="2", problem="late", quote=QUOTE)
    made, stats, groups = wrote(tmp_path, waiting, late)
    assert (made, names(tmp_path), groups[0]["not_rated"]) == ([], [], ["pA/T1:2"])
    assert stats == {"drafts": 0, "first_hits": 0, "blocked": 0}
    made, _, groups = wrote(tmp_path, note(1, "alpha bravo charlie", issue_number="7", problem="P", quote=QUOTE))
    assert (made, groups, names(tmp_path)) == ([], [], [])
