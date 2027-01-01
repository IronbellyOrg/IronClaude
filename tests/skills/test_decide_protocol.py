"""The script checks of the Decide skill: evidence, legend and dependencies (Task 15).

All text in the fixtures is invented.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review.decide.eval import _proc
from superclaude.cli.review.decide.pipeline import evidence

FIXTURES = Path(__file__).resolve().parent / "decide" / "fixtures"
CHAT_REF = "shed-2026-01-02"
COMMENT = "Invented comment: use the green door."
COMMENT_URL = "https://github.com/IronbellyOrg/IronClaude/issues/1#issuecomment-5550001"


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def refuse(argv, **_: Any):
        raise AssertionError(f"a test reached for the network: {argv}")

    monkeypatch.setattr(_proc, "run_readonly", refuse)
    monkeypatch.setattr(evidence, "subprocess", SimpleNamespace(run=refuse))


def fake_gh(monkeypatch, body: str = COMMENT, code: int = 0, stderr: str = ""):
    """Stand in for `gh api`: the listed comment's body, or a failure."""
    seen: list[list[str]] = []

    def run(argv, **_: Any):
        _proc.check_allowed(argv)  # the real helper would accept this command
        seen.append(argv)
        out = json.dumps({"body": body}) if code == 0 else ""
        return subprocess.CompletedProcess(argv, code, out, stderr)

    monkeypatch.setattr(evidence, "subprocess", SimpleNamespace(run=run))
    return seen


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_the_fixtures_match_their_hash_manifest():
    manifest = json.loads((FIXTURES / "manifest.json").read_text())
    files = sorted(p.name for p in FIXTURES.iterdir() if p.name != "manifest.json")
    assert sorted(manifest) == files
    assert {n: sha(FIXTURES / n) for n in files} == manifest


class Run:
    """A run folder with the invented record and owner message as sources and snapshots."""

    def __init__(self, tmp_path: Path) -> None:
        self.dir = tmp_path / "run"
        self.root = tmp_path / "repo"
        (self.dir / "snapshots").mkdir(parents=True)
        self.root.mkdir()
        (self.root / ".git").write_text("")
        for name in ("record.md", "owner-chat.txt"):
            shutil.copy(FIXTURES / name, self.root / name)
            shutil.copy(FIXTURES / name, self.dir / "snapshots" / name)
        self.record = str(self.root / "record.md")
        self.chat = (FIXTURES / "owner-chat.txt").read_text()
        self.request = {
            "schema": "decide-request/1",
            "run_id": "20261223T000000Z-invented",
            "output_dir": str(self.dir),
            "repo": "IronbellyOrg/IronClaude",
            "config": "standard",
            "decisions": [
                {
                    "id": i,
                    "title": "Invented",
                    "question": "Which colour?",
                    "options": [
                        {"id": "o1", "text": "Blue"},
                        {"id": "o2", "text": "Red"},
                    ],
                    "source_refs": [self.record],
                }
                for i in ("d1", "d2")
            ],
            "owner_origin": [{"kind": "chat", "ref": CHAT_REF, "text": self.chat}],
            "origin": {
                "kind": "chat",
                "requested_by": "test",
                "session": "s",
                "worktree": str(self.root),
            },
        }
        self.legend = {
            "records": [
                {
                    "record": self.record,
                    "digest": sha(self.root / "record.md"),
                    "entries": [
                        {
                            "state_word": "ANSWERED",
                            "legend_line": "- ANSWERED: the owner replied to this question.",
                            "label": "Owner answer",
                        },
                        {
                            "state_word": "ACCEPTED",
                            "legend_line": "- ACCEPTED: an agent adopted this choice; it can be lifted.",
                            "label": "Agent-accepted default",
                        },
                    ],
                }
            ]
        }

    def entry(self, quote: str, line: int, **over: Any) -> dict[str, Any]:
        return {
            "id": "e1",
            "source": self.record,
            "snapshot": "snapshots/record.md",
            "digest": sha(self.dir / "snapshots" / "record.md"),
            "retrieved_at": "2026-12-23T00:00:00Z",
            "location": {"lines": [line, line]},
            "quotation": quote,
            "speaker": "record",
            "source_type": "record row",
            "questions": ["d1"],
            "label": "Unverified",
            **over,
        }

    def cli(self, name: str, *args: str) -> tuple[int, str]:
        result = CliRunner().invoke(
            main, ["review", "decide", name, "--dir", str(self.dir), *args]
        )
        return result.exit_code, result.output

    def request_args(self) -> list[str]:
        path = self.dir / "request.json"
        path.write_text(json.dumps(self.request))
        return ["--request", str(path)]

    def evidence(
        self, *entries: dict[str, Any], searched: list | None = None
    ) -> tuple[int, dict[str, Any], str]:
        (self.dir / "legend-map.json").write_text(json.dumps(self.legend))
        (self.dir / "evidence.json").write_text(
            json.dumps({"entries": list(entries), "searched": searched or []})
        )
        code, text = self.cli("evidence", *self.request_args())
        return code, json.loads((self.dir / "evidence.json").read_text()), text


@pytest.fixture
def run(tmp_path: Path) -> Run:
    return Run(tmp_path)


BLUE = "Paint the invented shed blue"
GREEN = "The invented shed gets a green door."


def test_a_verified_owner_answer_and_an_agent_default_are_kept(run: Run):
    row = run.entry(
        "| S1 | ANSWERED | Paint the invented shed blue (chat ref shed-2026-01-02). |",
        9,
        label="Owner answer",
        record=run.record,
        state_word="ANSWERED",
        origin_ref=CHAT_REF,
    )
    default = run.entry(
        GREEN,
        10,
        id="e2",
        label="Agent-accepted default",
        record=run.record,
        state_word="ACCEPTED",
    )
    code, data, text = run.evidence(row, default)
    assert code == 0, text
    assert [e["id"] for e in data["entries"]] == ["e1", "e2"] and data["dropped"] == []


def test_an_agent_default_relabelled_as_an_owner_answer_is_rejected(run: Run):
    forged = run.entry(
        GREEN,
        10,
        label="Owner answer",
        record=run.record,
        state_word="ACCEPTED",
        origin_ref=CHAT_REF,
    )
    code, data, _ = run.evidence(forged, searched=searched(run))
    assert code == 20 and data["entries"] == []
    assert "legend gives Agent-accepted default" in data["dropped"][0]["reason"]


def test_an_agent_comment_under_the_owner_login_with_no_listed_id_is_rejected(
    run: Run, monkeypatch
):
    forged = run.entry(GREEN, 10, label="Owner ruling", speaker="owner login")
    code, data, _ = run.evidence(forged, searched=searched(run))
    assert code == 20
    assert "without an owner-origin route" in data["dropped"][0]["reason"]
    run.request["owner_origin"] = [{"kind": "comment", "ref": "5550001"}]
    # the listed id typed onto a record row does not make that row the comment
    typed = run.entry(
        GREEN,
        10,
        label="Owner ruling",
        origin_ref="5550001",
        location={"lines": [10, 10], "comment": "5550001"},
    )
    assert run.evidence(typed, searched=searched(run))[0] == 20
    listed = comment_entry(run, location={"lines": [1, 1], "comment": "5550002"})
    assert run.evidence(listed, searched=searched(run))[0] == 20
    listed["location"]["comment"] = "5550001"
    seen = fake_gh(monkeypatch, body=COMMENT.replace(" ", "\r\n", 1))
    assert run.evidence(listed, searched=searched(run))[0] == 0
    assert seen == [
        ["gh", "api", "repos/IronbellyOrg/IronClaude/issues/comments/5550001"]
    ]


def comment_entry(run: Run, **over: Any) -> dict[str, Any]:
    """An entry that quotes a saved copy of the listed comment 5550001."""
    saved = run.dir / "snapshots" / "comment.txt"
    saved.write_text(COMMENT + "\n")
    return run.entry(
        "use the green door.",
        1,
        **{
            "source": "comment:5550001",
            "snapshot": "snapshots/comment.txt",
            "digest": sha(saved),
            "label": "Owner ruling",
            "origin_ref": "5550001",
            "location": {"lines": [1, 1], "comment": "5550001"},
            **over,
        },
    )


def searched(run: Run) -> list[dict[str, str]]:
    return [{"source": run.record, "note": "searched, nothing relevant"}]


def test_an_invented_legend_line_is_rejected(run: Run):
    run.legend["records"][0]["entries"][0]["legend_line"] = "- ANSWERED: signed off."
    (run.dir / "legend-map.json").write_text(json.dumps(run.legend))
    code, text = run.cli("legend")
    assert code == 20 and "the legend line is not a whole line" in text


def test_a_true_legend_exits_0(run: Run):
    (run.dir / "legend-map.json").write_text(json.dumps(run.legend))
    assert run.cli("legend")[0] == 0


def test_a_deleted_supporting_quote_makes_evidence_fail(run: Run):
    entry = run.entry(GREEN, 10)
    snapshot = run.dir / "snapshots" / "record.md"
    snapshot.write_text(snapshot.read_text().replace(GREEN, "(removed)"))
    entry["digest"] = sha(snapshot)
    code, data, _ = run.evidence(entry)
    assert code == 1 and data["entries"] == []  # it was the source's only quotation
    assert data["dropped"][0]["reason"] == "the quotation is not in the cited lines"


def test_a_quote_that_differs_only_in_spacing_passes(run: Run):
    entry = run.entry(
        "paint the invented shed blue, and ask again",
        1,
        source=f"chat:{CHAT_REF}",
        snapshot="snapshots/owner-chat.txt",
        digest=sha(run.dir / "snapshots" / "owner-chat.txt"),
        location={"lines": [1, 2]},
        label="Owner direction",
        origin_ref=CHAT_REF,
    )
    code, data, text = run.evidence(entry, searched=searched(run))
    assert code == 0, text
    assert len(data["entries"]) == 1


def test_a_quote_that_differs_in_one_word_fails(run: Run):
    entry = run.entry("The invented shed gets a red door.", 10)
    code, data, _ = run.evidence(entry, searched=searched(run))
    assert code == 20 and data["entries"] == []


@pytest.mark.parametrize(
    ("over", "reason"),
    [
        ({"contradiction": "the record is better"}, "states a conclusion"),
        ({"opinion": "blue"}, "unknown field"),
        ({"quotation": ""}, "missing quotation"),
        ({"source": "/etc/hostname"}, "outside what the run may read"),
        ({"snapshot": "../repo/record.md"}, "outside the snapshots folder"),
        ({"digest": "0" * 64}, "the snapshot changed"),
        ({"label": "Inference"}, "is not a label of a quotation"),
    ],
)
def test_an_entry_that_breaks_a_rule_is_dropped_and_logged(run: Run, over, reason):
    code, data, _ = run.evidence(run.entry(GREEN, 10, **over), searched=searched(run))
    assert code == 20 and data["entries"] == []
    assert reason in data["dropped"][0]["reason"]


def test_a_dropped_entry_still_counts_when_the_check_runs_again(run: Run):
    run.evidence(run.entry("not there", 10), searched=searched(run))
    assert run.cli("evidence", *run.request_args())[0] == 0  # nothing new was dropped
    assert json.loads((run.dir / "evidence.json").read_text())["dropped"]


def test_a_named_source_needs_a_quotation_or_a_searched_line(run: Run):
    code, _, text = run.evidence()
    assert code == 1 and "no quotation and no searched line" in text
    assert run.evidence(searched=searched(run))[0] == 0


def edges(run: Run, *pairs: tuple[str, str]) -> tuple[int, str]:
    rows = [{"card": a, "depends_on": b, "premise": "p"} for a, b in pairs]
    (run.dir / "edges.json").write_text(json.dumps({"edges": rows}))
    return run.cli("deps", *run.request_args())


def test_a_dependency_cycle_ends_with_a_named_error(run: Run):
    code, text = edges(run, ("d1", "d2"), ("d2", "d1"))
    assert code == 20 and "E-DEPS-CYCLE: d1 -> d2 -> d1" in text


def test_edges_between_known_cards_pass_and_an_unknown_card_fails(run: Run):
    assert edges(run, ("d2", "d1"))[0] == 0
    code, text = edges(run, ("d2", "d9"))
    assert code == 1 and "E-DEPS-UNKNOWN-ID: d9" in text


def test_words_shared_with_the_owner_message_give_no_owner_label(run: Run):
    shared = run.entry("invented shed", 10, label="Owner answer", origin_ref=CHAT_REF)
    code, data, _ = run.evidence(shared, searched=searched(run))
    assert code == 20 and data["entries"] == []
    assert "without an owner-origin route" in data["dropped"][0]["reason"]


def test_an_accepted_row_relabelled_with_the_answered_state_word_is_rejected(
    run: Run,
):
    forged = run.entry(
        GREEN,
        10,
        label="Owner answer",
        record=run.record,
        state_word="ANSWERED",
        origin_ref=CHAT_REF,
    )
    code, data, _ = run.evidence(forged, searched=searched(run))
    assert code == 20 and data["entries"] == []
    assert "a row of the named record" in data["dropped"][0]["reason"]


@pytest.mark.parametrize(
    "line", ["ACCEPTED", "| S2 | ACCEPTED | The invented shed gets a green door. |"]
)
def test_a_fragment_or_a_table_row_is_not_a_legend_line(run: Run, line: str):
    row = run.legend["records"][0]["entries"][1]
    row.update(legend_line=line, label="Owner answer")
    (run.dir / "legend-map.json").write_text(json.dumps(run.legend))
    code, text = run.cli("legend")
    assert code == 20 and "not a whole line" in text


@pytest.mark.parametrize(
    "quote", ["allowed to merge", "Agents are not", "allow", "can"]
)
def test_part_of_a_word_is_not_a_quotation(run: Run, quote: str):
    snapshot = run.dir / "snapshots" / "record.md"
    snapshot.write_text("Agents are disallowed to merge; they can't, not-allowed.\n")
    entry = run.entry(quote, 1, digest=sha(snapshot))
    assert run.evidence(entry, searched=searched(run))[0] == 20


def test_a_record_the_request_lists_needs_coverage_too(run: Run):
    listed = run.root.parent / "other-record.md"
    listed.write_text("Invented.\n")
    run.request["records"] = [{"path": str(listed)}]
    code, _, text = run.evidence(searched=searched(run))
    assert code == 1 and str(listed) in text
    both = [*searched(run), {"source": str(listed), "note": "searched, nothing"}]
    assert run.evidence(searched=both)[0] == 0


def test_a_comment_id_given_as_a_number_does_not_crash(run: Run, monkeypatch):
    fake_gh(monkeypatch)
    run.request["owner_origin"] = [{"kind": "comment", "ref": 5550001}]
    entry = comment_entry(
        run, origin_ref=5550001, location={"lines": [1, 1], "comment": 5550001}
    )
    code, data, text = run.evidence(entry, searched=searched(run))
    assert code == 0, text
    assert len(data["entries"]) == 1


def test_a_saved_file_that_is_not_the_comment_gets_no_owner_label(
    run: Run, monkeypatch
):
    fake_gh(monkeypatch)
    run.request["owner_origin"] = [{"kind": "comment", "ref": "5550001", "text": GREEN}]
    forged = run.entry(
        GREEN,
        10,
        label="Owner answer",
        source="comment:5550001",
        origin_ref="5550001",
        location={"lines": [10, 10], "comment": "5550001"},
    )
    code, data, _ = run.evidence(forged, searched=searched(run))
    assert code == 20 and data["entries"] == []


def test_a_comment_that_does_not_exist_drops_the_entry(run: Run, monkeypatch):
    fake_gh(monkeypatch, code=1, stderr="gh: Not Found (HTTP 404)")
    run.request["owner_origin"] = [{"kind": "comment", "ref": "5550001"}]
    assert run.evidence(comment_entry(run), searched=searched(run))[0] == 20


def test_a_failed_read_leaves_the_evidence_file_as_it_was(run: Run, monkeypatch):
    fake_gh(monkeypatch, code=1, stderr="gh: connection refused")
    run.request["owner_origin"] = [{"kind": "comment", "ref": "5550001"}]
    entry = comment_entry(run)
    code, data, text = run.evidence(entry, searched=searched(run))
    assert code == 1 and "E-GH" in text
    assert data == {"entries": [entry], "searched": searched(run)}


def use_record(run: Run, extra: str) -> str:
    """Append to the record and keep its snapshot and legend digest in step."""
    record = run.root / "record.md"
    record.write_text(record.read_text() + extra)
    shutil.copy(record, run.dir / "snapshots" / "record.md")
    run.legend["records"][0]["digest"] = sha(record)
    return str(len(record.read_text().splitlines()))


def answered(run: Run, quote: str, first: int, last: int, **over: Any):
    return run.entry(
        quote,
        first,
        location={"lines": [first, last]},
        **{
            "label": "Owner answer",
            "record": run.record,
            "state_word": "ANSWERED",
            "origin_ref": CHAT_REF,
            **over,
        },
    )


@pytest.mark.parametrize(
    "extra",
    [
        "| S3 | ACCEPTED | Green door unless S1 is ANSWERED again (chat ref shed-2026-01-02). |\n",
        "\n- S3 ACCEPTED: green door unless S1 is ANSWERED again (chat ref shed-2026-01-02).\n",
        "\n- S3 ACCEPTED: green door unless S1 is\n  ANSWERED again (chat ref shed-2026-01-02).\n",
    ],
)
def test_a_state_word_inside_another_entry_is_not_its_state(run: Run, extra: str):
    end = int(use_record(run, extra))
    forged = answered(run, "ANSWERED again", end, end)
    code, data, _ = run.evidence(forged, searched=searched(run))
    assert code == 20 and data["entries"] == []
    assert "with that state" in data["dropped"][0]["reason"]


def test_a_quote_cannot_borrow_the_state_of_another_row(run: Run):
    forged = answered(run, "invented shed", 10, 10)
    assert run.evidence(forged, searched=searched(run))[0] == 20


def test_a_wrapped_list_item_is_quoted_across_its_line_break(run: Run):
    end = int(
        use_record(
            run,
            "\n- S4 ANSWERED: keep the invented\n  roof grey (chat ref shed-2026-01-02).\n",
        )
    )
    row = answered(run, "the invented roof grey", end - 1, end)
    code, data, text = run.evidence(row, searched=searched(run))
    assert code == 0, text
    plain = run.entry(
        "the invented roof grey", end - 1, location={"lines": [end - 1, end]}
    )
    plain["record"] = run.record
    assert run.evidence(plain, searched=searched(run))[0] == 0
    changed = answered(run, "the invented roof red", end - 1, end)
    assert run.evidence(changed, searched=searched(run))[0] == 20


@pytest.mark.parametrize(("ref", "code"), [("5550001", 0), ("55500012", 20)])
def test_a_row_may_cite_the_comment_by_its_web_address(run: Run, ref: str, code: int):
    url = COMMENT_URL.replace("5550001", ref)
    end = int(use_record(run, f"| S5 | ANSWERED | Grey roof, see {url} |\n"))
    run.request["owner_origin"] = [{"kind": "comment", "ref": "5550001"}]
    row = answered(run, "Grey roof", end, end, origin_ref="5550001")
    assert run.evidence(row, searched=searched(run))[0] == code


@pytest.mark.parametrize(
    "key", ["searched", "dropped", "sources", "records", "owner_origin", "source_refs"]
)
def test_a_number_where_a_list_belongs_is_bad_input(run: Run, key: str):
    data: dict[str, Any] = {"entries": [], "searched": []}
    if key in ("searched", "dropped"):
        data[key] = 5
    elif key == "source_refs":
        run.request["decisions"][0][key] = 5
    else:
        run.request[key] = 5
    (run.dir / "evidence.json").write_text(json.dumps(data))
    assert run.cli("evidence", *run.request_args())[0] == 2


@pytest.mark.parametrize(
    "extra",
    [
        "\n- S3 ACCEPTED: green door.\n  - ANSWERED cards are unaffected (chat ref shed-2026-01-02).\n",
        "\n- S3 ACCEPTED: green door.\n\n  ANSWERED cards are unaffected (chat ref shed-2026-01-02).\n",
        "\n- S3 ACCEPTED: green door.\n\n  > ANSWERED cards are unaffected (chat ref shed-2026-01-02).\n",
        "\n- S3 ACCEPTED: green door.\n  > - ANSWERED cards are unaffected (chat ref shed-2026-01-02).\n",
        "\n> - S3 ACCEPTED: green door.\n>   - ANSWERED cards are unaffected (chat ref shed-2026-01-02).\n",
        "\n> - S3 ACCEPTED: green door.\nANSWERED cards are unaffected (chat ref shed-2026-01-02).\n",
        "\n  - S3 ACCEPTED: green door.\n\n\tANSWERED cards are unaffected (chat ref shed-2026-01-02).\n",
        "\n- S3 TRIMMED: green door.\n  - ANSWERED cards are unaffected (chat ref shed-2026-01-02).\n",
        "\n- S3 ACCEPTED: green door.\n| Id | State | Text |\n|---|---|---|\n| S9 | ANSWERED | cards are unaffected (chat ref shed-2026-01-02). |\n",
        "\n- S3 ~~ANSWERED~~ ACCEPTED: cards are unaffected (chat ref shed-2026-01-02).\n",
    ],
    ids=[
        "sub-item",
        "indented-paragraph",
        "indented-quote",
        "quoted-sub-list",
        "list-inside-a-quote",
        "line-after-a-quote",
        "tab-indent",
        "unmapped-parent",
        "table-after-item",
        "struck-through",
    ],
)
def test_a_line_that_does_not_state_its_own_state_gives_no_owner_label(run: Run, extra):
    end = int(use_record(run, extra))
    forged = answered(run, "cards are unaffected", end, end)
    code, data, _ = run.evidence(forged, searched=searched(run))
    assert code == 20 and data["entries"] == []
    assert "with that state" in data["dropped"][0]["reason"]


def test_a_nested_line_is_unverified_and_a_first_column_one_keeps_its_state(run: Run):
    end = int(
        use_record(
            run,
            "\n- Questions about the roof:\n  - ANSWERED: slate (chat ref shed-2026-01-02).\n",
        )
    )
    row = answered(run, "slate", end, end)
    assert run.evidence(row, searched=searched(run))[0] == 20
    plain = run.entry("slate", end, record=run.record)
    assert run.evidence(plain, searched=searched(run))[0] == 0
    end = int(use_record(run, "\n- S6 ANSWERED: zinc (chat ref shed-2026-01-02).\n"))
    row = answered(run, "zinc", end, end)
    code, _, text = run.evidence(row, searched=searched(run))
    assert code == 0, text
