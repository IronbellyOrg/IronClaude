"""Harvest, eligibility E1 to E13, the issue 409 matcher, strata, quotas and the seeded draw.

Synthetic data only: every transcript, comment and decision record below is invented.
The real session folders, the owner memory folder and `gh` are never touched: scan roots
are `tmp_path` folders and `_proc.run_readonly` is patched.
"""

from __future__ import annotations

import json
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.review.decide.eval import _proc, harvest

T0 = datetime(2026, 3, 2, 9, 0, tzinfo=timezone.utc)
MAIN = "-home-coder-workspaces-IronClaude-main"
WORKTREE = "-home-coder-workspaces-worktrees-IronClaude-issue-9"
OWNER = "owner-x"
SECRET = "sk-" + "x" * 24
STAND_IN_409 = """# Synthetic stand-in for the issue 409 record

| Q | Topic | State | Decided |
|---|---|---|---|
| Q1 | Retry budget policy for the nightly sync job | ANSWERED | 2026-03-02 option 2 |
| Q7 | How should the cache entries expire | ANSWERED | 2026-03-02 fixed |
| Q8 | Where the report archive lives | ACCEPTED | |

### Q9. Which reviewer owns the audit rota
"""


def ts(minutes: float) -> str:
    return (T0 + timedelta(minutes=minutes)).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def user(text, m, **extra):
    entry = {
        "type": "user",
        "timestamp": ts(m),
        "message": {"role": "user", "content": text},
    }
    return {**entry, **extra}


def agent(text, m):
    return {
        "type": "assistant",
        "timestamp": ts(m),
        "message": {"role": "assistant", "content": [{"type": "text", "text": text}]},
    }


def ask_tool(questions, m, tool_id="tu1"):
    block = {
        "type": "tool_use",
        "id": tool_id,
        "name": "AskUserQuestion",
        "input": {
            "questions": [
                {
                    "question": q,
                    "header": "Pick",
                    "multiSelect": False,
                    "options": [{"label": lb, "description": "d"} for lb in labels],
                }
                for q, labels in questions
            ]
        },
    }
    return {
        "type": "assistant",
        "timestamp": ts(m),
        "message": {"role": "assistant", "content": [block]},
    }


def tool_result(text, m, tool_id="tu1"):
    block = {"type": "tool_result", "tool_use_id": tool_id, "content": text}
    return {
        "type": "user",
        "timestamp": ts(m),
        "message": {"role": "user", "content": [block]},
    }


def decision_text(question, options=("Fixed time to live", "Sliding window"), rec=None):
    lines = [f"DECISION NEEDED: {question}"]
    for i, opt in enumerate(options):
        tag = " (Recommended)" if rec == i else ""
        lines.append(f"{chr(ord('A') + i)}) {opt}{tag}")
    return "\n".join(lines)


def session(
    question="how should module alpha cache expire?",
    answer="Option B: sliding window, it keeps hot entries.",
    options=("Fixed time to live", "Sliding window"),
    rec=None,
    start=0.0,
    lead=True,
    answer_ts=True,
    gap=None,
):
    """Entries of one synthetic session: lead-in, an ask, a note, the owner's answer."""
    out = []
    if lead:
        out.append(user("Please settle the open cache question.", start))
        out.append(agent("I read the cache module.", start + 1))
    out.append(agent(decision_text(question, options, rec), start + 2))
    if gap != "":
        out.append(agent(gap or "Noted the memory cost.", start + 3))
    final = user(answer, start + 10)
    if not answer_ts:
        del final["timestamp"]
    out.append(final)
    return out


def write_session(root: Path, folder: str, name: str, entries) -> Path:
    path = root / folder / f"{name}.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(json.dumps(e) for e in entries) + "\n", encoding="utf-8")
    return path


class FakeGh:
    def __init__(self) -> None:
        self.calls: list[list[str]] = []
        self.comments: list[dict] = []
        self.returncode = 0

    def __call__(self, argv, **kwargs):
        self.calls.append(list(argv))
        out = json.dumps(self.comments) if self.returncode == 0 else ""
        return subprocess.CompletedProcess(argv, self.returncode, stdout=out, stderr="")


@pytest.fixture
def gh(monkeypatch):
    fake = FakeGh()
    monkeypatch.setattr(_proc, "run_readonly", fake)
    return fake


@pytest.fixture
def roots(tmp_path: Path):
    matcher = tmp_path / "stand-in-409.md"
    matcher.write_text(STAND_IN_409, encoding="utf-8")
    s1 = tmp_path / "projects"
    s1.mkdir()
    return s1, matcher


def run(roots, **kw):
    s1, matcher = roots
    return harvest.harvest(
        s1_root=s1, matcher_file=matcher, owner_login=OWNER, s3_dir=s1 / "none",
        s2_root=s1 / "none", **kw,
    )  # fmt: skip


def one(roots, gh, entries, **kw):
    """Harvest a single synthetic session; return (eligible rows, excluded rows)."""
    write_session(roots[0], MAIN, "s1", entries)
    result = run(roots, **kw)
    return result.rows, result.excluded


# ---------------------------------------------------------------- E1 to E13


def test_base_session_is_eligible(roots, gh):
    rows, excluded = one(roots, gh, session())
    assert len(rows) == 1 and excluded == []
    row = rows[0]
    assert row["source"] == "S1" and row["ask_at"] == ts(2)[:19] + "Z"
    assert row["strata"]["option_count"] == 2 and row["strata"]["binary"] is True


def long_gap():
    return "x " * (harvest.CONTEXT_LIMIT_BYTES // 2 + 10)


EXCLUDED = [
    ("E1", dict(answer_ts=False)),
    ("E2", dict(options=("the only way",), answer="Option A: the only way")),
    ("E3", dict(answer="Neither of those; rebuild the whole thing on a database.")),
    ("E4", dict(lead=False, gap="")),
    ("E5", dict(question="how should the /sc:decide baseline cache expire?")),
    ("E6", dict(answer="yes")),
    ("E7", dict(answer="Option B, as I said on the dashboard")),
    ("E8", dict(answer=f"Option B; the key is {SECRET}")),
    ("E9", dict(answer="<task-notification>Option B</task-notification>")),
    ("E9", dict(answer="The owner said option B, sliding window")),
    ("E10", dict(answer="You decide, either is fine")),
    ("E10", dict(answer="Option A, later")),
    ("E11", dict(gap=long_gap())),
    ("E13", dict(question="how should the cache entries expire?")),
]


@pytest.mark.parametrize(
    ("rule", "mods"), EXCLUDED, ids=lambda v: v if isinstance(v, str) else ""
)
def test_each_rule_excludes(roots, gh, rule, mods):
    rows, excluded = one(roots, gh, session(**mods))
    assert rows == []
    assert [e["rule"] for e in excluded] == [rule]
    assert rule in excluded[0]["rules"]


ADMITTED = [
    dict(answer="B"),
    dict(answer="B. it is simpler"),
    dict(answer='The owner said "Option B, sliding window" and moved on'),
    dict(answer="Option A, we can revisit the expiry numbers later in the quarter"),
    dict(
        question="how should the cache entries expire?", start=60 * 24 * 7
    ),  # E13 date differs
    dict(answer="Go with the fixed time to live, it is simpler"),
]


@pytest.mark.parametrize(
    "mods", ADMITTED, ids=lambda m: m["answer"] if "answer" in m else "date"
)
def test_admitting_variants(roots, gh, mods):
    rows, excluded = one(roots, gh, session(**mods))
    assert (len(rows), excluded) == (1, [])


def test_e12_one_ask_yields_at_most_two_cases(roots, gh):
    asks = [(f"question number {n}?", (f"Alpha {n}", f"Beta {n}")) for n in (1, 2, 3)]
    entries = [
        user("Please settle three things.", 0),
        agent("I read the notes.", 1),
        ask_tool(asks, 2),
        tool_result(
            'User has answered your questions: "question number 1?"="Alpha 1", '
            '"question number 2?"="Beta 2", "question number 3?"="Alpha 3".',
            9,
        ),
    ]
    rows, excluded = one(roots, gh, entries)
    assert [r["decision_index"] for r in rows] == [0, 1]
    assert [(e["rule"], e["decision_index"]) for e in excluded] == [("E12", 2)]


def test_ask_user_question_partial_answer_is_e10(roots, gh):
    asks = [
        ("first thing?", ("Alpha 1", "Beta 1")),
        ("second thing?", ("Alpha 2", "Beta 2")),
    ]
    entries = [
        user("Please settle two things.", 0),
        ask_tool(asks, 2),
        tool_result('User has answered your questions: "first thing?"="Beta 1".', 9),
    ]
    rows, excluded = one(roots, gh, entries)
    assert [r["decision_index"] for r in rows] == [0]
    assert [(e["rule"], e["decision_index"]) for e in excluded] == [("E10", 1)]


def test_sidechain_and_unanswered_asks_make_no_candidate(roots, gh):
    entries = session()
    entries[2]["isSidechain"] = True
    write_session(roots[0], MAIN, "side", entries)
    write_session(roots[0], MAIN, "open", session()[:-1])  # no owner message follows
    result = run(roots)
    assert result.rows == [] and result.excluded == []


# ---------------------------------------------------------------- duplicates, sources


def test_duplicates_collapse_to_the_earliest_ask(roots, gh):
    write_session(roots[0], MAIN, "late", session(start=30))
    write_session(roots[0], WORKTREE, "early", session(start=0))
    result = run(roots)
    assert [r["session"].endswith("early.jsonl") for r in result.rows] == [True]
    assert [(e["rule"], e["duplicate_of"]) for e in result.excluded] == [
        ("DUP", result.rows[0]["id"])
    ]


def test_worktree_session_under_the_second_pattern_is_read(roots, gh):
    write_session(roots[0], WORKTREE, "wt", session())
    write_session(roots[0], "-home-coder-workspaces-elsewhere", "x", session())
    result = run(roots)
    assert result.stats["s1_files"] == 1
    assert [r["session"].endswith(f"{WORKTREE}/wt.jsonl") for r in result.rows] == [
        True
    ]


def test_memory_and_decision_records_are_pointers_only(roots, gh, tmp_path):
    memory = tmp_path / "memory"
    memory.mkdir()
    (memory / "owner-answer.md").write_text(
        decision_text("a memory-only question?") + "\nOption A", encoding="utf-8"
    )
    s2 = tmp_path / "repo"
    (s2 / ".dev" / "x").mkdir(parents=True)
    (s2 / ".dev" / "x" / "owner-questions-1.md").write_text("Q: 1", encoding="utf-8")
    result = harvest.harvest(
        s1_root=roots[0],
        matcher_file=roots[1],
        owner_login=OWNER,
        s3_dir=memory,
        s2_root=s2,
    )
    assert result.rows == [] and result.excluded == []
    assert (result.stats["s3_pointer_files"], result.stats["s2_pointer_files"]) == (
        1,
        1,
    )


def comment(cid, login, body, minute, issue=5):
    return {
        "id": cid,
        "user": {"login": login},
        "body": body,
        "created_at": ts(minute)[:19] + "Z",
        "issue_url": f"https://api.github.com/repos/{harvest.REPO}/issues/{issue}",
    }


def test_s4_owner_comment_answering_an_options_comment(roots, gh):
    gh.comments = [
        comment(11, "helper-bot", decision_text("which retry style for issue 5?"), 0),
        comment(12, "someone-else", "Option A", 1),
        comment(13, OWNER, "Option B: sliding window, it keeps hot entries.", 5),
        comment(14, "helper-bot", decision_text("a second question?"), 6),
        comment(
            15,
            OWNER,
            "Option A: fixed\n\n\U0001f916 Generated with [Claude Code](x)",
            9,
        ),
    ]
    result = run(roots)
    assert [
        (r["source"], r["ask_ref"], r["answer_ref"], r["issue"]) for r in result.rows
    ] == [("S4", "comment 11", "comment 13", 5)]
    assert [(e["rule"], e["answer_ref"]) for e in result.excluded] == [
        ("E9", "comment 15")
    ]


def test_gh_goes_through_proc_against_the_fork_only(roots, gh):
    run(roots)
    (argv,) = gh.calls
    assert argv[:2] == ["gh", "api"]
    assert argv[2].startswith("repos/IronbellyOrg/IronClaude/")
    assert harvest.REPO == "IronbellyOrg/IronClaude"
    _proc.check_allowed(argv)  # the real allow-list accepts the call (read-only)
    assert "subprocess" not in vars(harvest)


def test_gh_failure_is_a_named_error(roots, gh):
    gh.returncode = 4
    with pytest.raises(harvest.HarvestError) as err:
        run(roots)
    assert err.value.code == "E-GH"


def test_fetch_comments_passes_a_600_second_timeout_and_the_same_gh_call(monkeypatch):
    seen: list[tuple[list[str], dict]] = []

    def fake(argv, **kwargs):
        seen.append((list(argv), kwargs))
        return subprocess.CompletedProcess(argv, 0, stdout="[]", stderr="")

    monkeypatch.setattr(_proc, "run_readonly", fake)
    assert harvest.fetch_comments() == []
    ((argv, kwargs),) = seen
    assert kwargs == {"timeout": 600}
    assert argv == [
        "gh",
        "api",
        f"repos/{harvest.REPO}/issues/comments?per_page=100&sort=created&direction=asc",
        "--paginate",
    ]


def test_fetch_comments_timeout_is_a_named_error(monkeypatch):
    def timed_out(argv, **kwargs):
        raise subprocess.TimeoutExpired(argv, kwargs["timeout"])

    monkeypatch.setattr(_proc, "run_readonly", timed_out)
    with pytest.raises(harvest.HarvestError) as err:
        harvest.fetch_comments()
    assert err.value.code == "E-GH"


def run_fetch(out: Path):
    with pytest.raises(SystemExit) as stop:
        harvest.fetch_comments_main(["--out", str(out)])
    return stop.value.code


def test_fetch_comments_main_writes_the_comment_list_and_prints_only_a_count(
    gh, tmp_path, capsys
):
    gh.comments = [
        comment(11, "helper-bot", "invented body one, never printed", 0),
        comment(12, OWNER, "invented body two, never printed", 1),
    ]
    out = tmp_path / "private" / "comments.json"
    assert run_fetch(out) == 0
    assert json.loads(out.read_text(encoding="utf-8")) == gh.comments
    shown = capsys.readouterr()
    assert shown.out.strip() == "comments: 2" and shown.err == ""
    (argv,) = gh.calls
    _proc.check_allowed(argv)  # the call is the read-only one `_proc` allows
    assert argv[2].startswith(f"repos/{harvest.REPO}/")


def test_fetch_comments_main_refuses_an_output_path_inside_a_git_checkout(
    gh, tmp_path, capsys
):
    checkout = tmp_path / "checkout"
    (checkout / ".git").mkdir(parents=True)
    out = checkout / "sub" / "comments.json"
    assert run_fetch(out) == 1
    assert "E-PRIVATE-ROOT" in capsys.readouterr().err
    assert not out.exists() and gh.calls == []


def test_fetch_comments_main_reports_a_failed_read_as_e_gh_with_exit_1(
    gh, tmp_path, capsys
):
    gh.returncode = 4
    out = tmp_path / "private" / "comments.json"
    assert run_fetch(out) == 1
    shown = capsys.readouterr()
    assert shown.err.startswith("E-GH:") and shown.out == ""
    assert not out.exists()


def test_fetch_comments_main_without_out_is_a_usage_error(gh):
    with pytest.raises(SystemExit) as stop:
        harvest.fetch_comments_main([])
    assert stop.value.code == 2 and gh.calls == []


# ---------------------------------------------------------------- the issue 409 matcher


def test_409_matcher_needs_the_question_text_and_the_answer_date(tmp_path):
    path = tmp_path / "rec.md"
    path.write_text(STAND_IN_409, encoding="utf-8")
    rows = harvest.load_409(path)
    assert {r.qid for r in rows} == {"Q1", "Q7", "Q8", "Q9"}
    question = "DECISION NEEDED: how should the cache entries expire, fixed or sliding?"
    assert harvest.match_409(rows, question, "2026-03-02T09:10:00Z") == "Q7"
    assert (
        harvest.match_409(rows, question, "2026-03-03T09:10:00Z") is None
    )  # other day
    assert (
        harvest.match_409(rows, "what about the report archive", "2026-01-01T00:00:00Z")
        is None
    )
    assert (  # a record row with no date matches on the text alone
        harvest.match_409(
            rows, "Decide where the report archive lives", "2026-05-05T00:00:00Z"
        )
        == "Q8"
    )
    assert harvest.match_409(rows, "which reviewer owns the audit rota", None) == "Q9"
    assert (
        harvest.match_409(
            rows, "an unrelated question about colours", "2026-03-02T00:00:00Z"
        )
        is None
    )


def test_409_exclusion_is_logged_with_the_question_id(roots, gh):
    _, excluded = one(
        roots, gh, session(question="how should the cache entries expire?")
    )
    assert [(e["rule"], e["matched_409"]) for e in excluded] == [("E13", "Q7")]


def test_missing_409_record_stops_the_harvest(roots, gh, tmp_path, capsys):
    out = tmp_path / "out" / "pool.jsonl"
    with pytest.raises(SystemExit) as stop:
        harvest.harvest_main(["--out", str(out), "--s1-root", str(roots[0]),
                              "--matcher-file", str(tmp_path / "absent.md")])  # fmt: skip
    assert stop.value.code == 1
    assert "E-409-MISSING" in capsys.readouterr().err and not out.exists()


# ---------------------------------------------------------------- strata and pool files


def test_strata_tags(roots, gh):
    entries = session(
        question="which model alias should the cli use?",
        options=("Haiku", "Sonnet", "Opus"),
        rec=0,
        answer="Option C: opus",
    )
    rows, _ = one(roots, gh, entries)
    answered = T0 + timedelta(minutes=10)
    week = answered.strftime("%G-W%V")
    assert rows[0]["strata"] == {
        "option_count": 3, "binary": False, "override": True, "domain": "models", "week": week,
    }  # fmt: skip


def run_main(roots, tmp_path, capsys, extra=()):
    out = tmp_path / "private" / "pool.jsonl"
    with pytest.raises(SystemExit) as stop:
        harvest.harvest_main(
            ["--out", str(out), "--s1-root", str(roots[0]), "--matcher-file", str(roots[1]),
             "--owner-login", OWNER, "--s3-dir", str(tmp_path / "no3"),
             "--s2-root", str(tmp_path / "no2"), *extra]
        )  # fmt: skip
    return out, stop.value.code, capsys.readouterr().out


def test_pool_holds_references_only(roots, gh, tmp_path, capsys):
    write_session(
        roots[0], MAIN, "s1", session(answer="Option B: purple walrus window.")
    )
    write_session(
        roots[0], MAIN, "s2", session(question="which retry style?", answer="yes")
    )
    out, code, _ = run_main(roots, tmp_path, capsys)
    assert code == 0
    pool = [json.loads(ln) for ln in out.read_text(encoding="utf-8").splitlines()]
    assert len(pool) == 1 and set(pool[0]) == harvest.POOL_KEYS
    assert set(pool[0]["strata"]) == harvest.STRATA_KEYS
    excluded_text = out.with_name("excluded.jsonl").read_text(encoding="utf-8")
    for text in (out.read_text(encoding="utf-8"), excluded_text):
        for word in ("purple", "walrus", "sliding", "retry style", "Fixed time"):
            assert word not in text
    assert json.loads(excluded_text)["rule"] == "E6"
    assert harvest.read_pool(out.read_bytes()) == pool


def test_read_pool_refuses_a_row_with_text(tmp_path):
    row = {k: None for k in harvest.POOL_KEYS} | {"strata": {}, "question": "text"}
    with pytest.raises(harvest.HarvestError):
        harvest.read_pool((json.dumps(row) + "\n").encode())


def test_refuses_an_output_path_inside_a_git_checkout(roots, gh, tmp_path, capsys):
    checkout = tmp_path / "checkout"
    (checkout / ".git").mkdir(parents=True)
    out = checkout / "sub" / "pool.jsonl"
    with pytest.raises(SystemExit) as stop:
        harvest.harvest_main(["--out", str(out), "--s1-root", str(roots[0]),
                              "--matcher-file", str(roots[1])])  # fmt: skip
    assert stop.value.code == 1
    assert "E-PRIVATE-ROOT" in capsys.readouterr().err
    assert not out.exists() and gh.calls == []
    pool = tmp_path / "pool.jsonl"
    pool.write_text("", encoding="utf-8")
    with pytest.raises(SystemExit) as stop:
        harvest.select_main(
            ["--pool", str(pool), "--out", str(checkout / "selection.json")]
        )
    assert stop.value.code == 1


def test_fewer_than_thirty_eligible_prints_one_stop_line(roots, gh, tmp_path, capsys):
    for i in range(5):
        write_session(
            roots[0], MAIN, f"s{i}", session(question=f"how should module m{i} expire?")
        )
    _, code, out = run_main(roots, tmp_path, capsys)
    lines = [ln for ln in out.splitlines() if ln.startswith("DECISION NEEDED:")]
    assert code == 0 and len(lines) == 1 and "n = 5" in lines[0]
    assert "E=5" in out


def test_thirty_eligible_prints_no_stop_line(roots, gh, tmp_path, capsys):
    for i in range(30):
        write_session(
            roots[0], MAIN, f"s{i}",
            session(question=f"how should module m{i} expire?", start=i * 2000),
        )  # fmt: skip
    _, code, out = run_main(roots, tmp_path, capsys)
    assert code == 0 and "DECISION NEEDED" not in out and "E=30" in out


# ---------------------------------------------------------------- the draw


def mk(
    i, *, binary=False, override=False, session=None, week=None, domain=None, issue=None
):
    domains = harvest.cases.DOMAINS
    return {
        "id": f"d{i:04d}", "source": "S1", "session": session or f"s{i}",
        "ask_ref": f"s{i}:1", "answer_ref": f"s{i}:2", "decision_index": 0,
        "ask_at": ts(i), "answer_at": ts(i + 1), "issue": issue,
        "strata": {
            "option_count": 2 if binary else 3, "binary": binary, "override": override,
            "domain": domain or domains[i % len(domains)],
            "week": week or f"2026-W{10 + i % 10}",
        },
    }  # fmt: skip


def counts(rows, chosen, key):
    by_id = {r["id"]: r for r in rows}
    out: dict = {}
    for cid in chosen:
        value = key(by_id[cid])
        out[value] = out.get(value, 0) + 1
    return out


def test_seed_is_the_first_sixteen_hex_digits_of_the_digest():
    assert harvest.seed_of(b"") == int("e3b0c44298fc1c14", 16)


def test_binary_at_most_twelve(roots):
    rows = [mk(i, binary=i < 20) for i in range(40)]
    sel = harvest.draw(rows, 7)
    assert len(sel["chosen"]) == 30
    assert counts(rows, sel["chosen"], lambda r: r["strata"]["binary"])[True] == 12
    assert {s["rule"] for s in sel["skipped"]} == {"Q-BINARY-MAX"}


@pytest.mark.parametrize("seed", range(8))
def test_override_floor_takes_every_override_when_the_pool_has_six(seed):
    rows = [mk(i, override=i < 6) for i in range(40)]
    sel = harvest.draw(rows, seed)
    assert len(sel["chosen"]) == 30
    assert counts(rows, sel["chosen"], lambda r: r["strata"]["override"])[True] == 6
    assert sel["floors"]["override"] == {"nominal": 6, "required": 6, "got": 6}


def test_override_floor_takes_all_available_when_fewer_than_six():
    rows = [mk(i, override=i < 3) for i in range(40)]
    sel = harvest.draw(rows, 3)
    assert sel["floors"]["override"] == {"nominal": 6, "required": 3, "got": 3}


def test_multi_option_floor_check():
    rest = {"multi": 4, "override": 0, "both": 0}
    assert harvest.floors_feasible(5, 4, 0, rest) is None
    assert harvest.floors_feasible(3, 4, 0, rest) == "Q-FLOOR-MULTI"
    assert harvest.floors_feasible(5, 5, 0, rest) == "Q-FLOOR-MULTI"
    assert harvest.floors_feasible(5, 0, 1, rest) == "Q-FLOOR-OVERRIDE"
    both = {"multi": 6, "override": 6, "both": 0}
    assert harvest.floors_feasible(11, 6, 6, both) == "Q-FLOOR-BOTH"
    assert harvest.floors_feasible(12, 6, 6, both) is None
    assert (
        harvest.floors_feasible(6, 6, 6, {"multi": 6, "override": 6, "both": 6}) is None
    )


def test_three_or_more_options_at_least_ten():
    rows = [
        mk(i, binary=i < 25) for i in range(40)
    ]  # only 15 multi: binary cap leaves 15
    sel = harvest.draw(rows, 11)
    multi = counts(rows, sel["chosen"], lambda r: r["strata"]["binary"])[False]
    assert multi >= 10 and sel["floors"]["multi"]["got"] == multi


@pytest.mark.parametrize(
    ("cap", "rule", "make"),
    [
        (3, "Q-SESSION-MAX", lambda i: dict(session=f"s{i % 4}")),
        (6, "Q-WEEK-MAX", lambda i: dict(week=f"2026-W{10 + i % 3}")),
        (10, "Q-DOMAIN-MAX", lambda i: dict(domain=("tooling", "process")[i % 2])),
        (2, "Q-ISSUE-MAX", lambda i: dict(issue=900 + i % 5)),
    ],
)
def test_each_cap(cap, rule, make):
    rows = [mk(i, **make(i)) for i in range(60)]
    sel = harvest.draw(rows, 5)
    key = {
        "Q-SESSION-MAX": lambda r: r["session"],
        "Q-WEEK-MAX": lambda r: r["strata"]["week"],
        "Q-DOMAIN-MAX": lambda r: r["strata"]["domain"],
        "Q-ISSUE-MAX": lambda r: r["issue"],
    }[rule]
    got = counts(rows, sel["chosen"], key)
    assert max(got.values()) == cap and rule in {s["rule"] for s in sel["skipped"]}
    assert len(sel["chosen"]) == cap * len(got) < 30 or len(sel["chosen"]) == 30


def test_a_skipped_candidate_is_replaced_by_the_next_seeded_one():
    rows = [mk(i, binary=True, session="same" if i < 8 else None) for i in range(12)]
    saw_skip = False
    for seed in range(10):
        sel = harvest.draw(rows, seed, n=6)
        walk = sel["walk_order"]
        skipped = {s["id"] for s in sel["skipped"]}
        saw_skip |= bool(skipped)
        assert all(s["rule"] == "Q-SESSION-MAX" for s in sel["skipped"])
        assert sel["chosen"] == [cid for cid in walk if cid not in skipped][:6]
        assert sorted(walk) == sorted(r["id"] for r in rows)
    assert saw_skip


def test_tail_holds_only_candidates_after_the_thirtieth_pick():
    rows = [mk(i, binary=i % 2 == 0) for i in range(70)]
    sel = harvest.draw(rows, 9)
    walk, chosen = sel["walk_order"], sel["chosen"]
    assert len(chosen) == 30 and sel["skipped"]
    last = walk.index(chosen[-1])
    assert sel["tail"] == walk[last + 1 :]
    assert not set(sel["tail"]) & (set(chosen) | {s["id"] for s in sel["skipped"]})
    assert all(walk.index(s["id"]) < last for s in sel["skipped"])
    assert sel["beyond_drawn"] == len(sel["tail"])


def write_pool(path: Path, rows) -> None:
    path.write_text(harvest._jsonl(rows), encoding="utf-8")


def test_same_pool_bytes_give_byte_identical_selection(tmp_path, capsys):
    rows = [mk(i, binary=i % 3 == 0, override=i % 7 == 0) for i in range(60)]
    pool = tmp_path / "pool.jsonl"
    write_pool(pool, rows)
    outs = []
    for name in ("a.json", "b.json"):
        with pytest.raises(SystemExit) as stop:
            harvest.select_main(["--pool", str(pool), "--out", str(tmp_path / name)])
        assert stop.value.code == 0
        outs.append((tmp_path / name).read_bytes())
    assert outs[0] == outs[1]
    sel = json.loads(outs[0])
    assert sel["seed"] == harvest.seed_of(pool.read_bytes())
    other = tmp_path / "other.jsonl"
    write_pool(other, list(reversed(rows)))
    assert harvest.seed_of(other.read_bytes()) != sel["seed"]
    assert "beyond the drawn 30" in capsys.readouterr().out


def test_quota_shortfall_draws_24_and_prints_one_stop_line(tmp_path, capsys):
    rows = [mk(i, binary=i >= 12) for i in range(40)]  # 12 non-binary, 28 binary
    pool = tmp_path / "pool.jsonl"
    write_pool(pool, rows)
    with pytest.raises(SystemExit) as stop:
        harvest.select_main(["--pool", str(pool)])
    out = capsys.readouterr().out
    sel = json.loads((tmp_path / "selection.json").read_text(encoding="utf-8"))
    lines = [ln for ln in out.splitlines() if ln.startswith("DECISION NEEDED:")]
    assert stop.value.code == 0 and len(sel["chosen"]) == 24 and sel["tail"] == []
    assert len(lines) == 1 and "n = 24" in lines[0] and "40 eligible" in lines[0]
    assert {s["rule"] for s in sel["skipped"]} == {"Q-BINARY-MAX"}


def test_full_draw_prints_no_stop_line_and_reports_the_count_beyond(tmp_path, capsys):
    pool = tmp_path / "pool.jsonl"
    write_pool(pool, [mk(i) for i in range(44)])
    with pytest.raises(SystemExit):
        harvest.select_main(["--pool", str(pool)])
    out = capsys.readouterr().out
    assert "DECISION NEEDED" not in out
    assert "beyond the drawn 30: 14" in out


def test_select_is_reachable_through_cases_select_main(tmp_path, capsys):
    from superclaude.cli.review.decide.eval import cases

    pool = tmp_path / "pool.jsonl"
    write_pool(pool, [mk(i) for i in range(35)])
    with pytest.raises(SystemExit) as stop:
        cases.select_main(["--pool", str(pool)])
    assert stop.value.code == 0 and (tmp_path / "selection.json").is_file()
    assert "DECISION NEEDED" not in capsys.readouterr().out


# ---------------------------------------------------------------- select --n


def pool16(*, override=0):
    """16 rows: 10 in one ISO week, every other quota inside its cap; `override` override rows."""
    return [
        mk(i, override=i < override, week="2026-W20" if i < 10 else f"2026-W{30 + i}")
        for i in range(16)
    ]


def run_select(tmp_path, rows, *extra, name="selection.json"):
    pool = tmp_path / "pool.jsonl"
    write_pool(pool, rows)
    with pytest.raises(SystemExit) as stop:
        harvest.select_main(
            ["--pool", str(pool), "--out", str(tmp_path / name), *extra]
        )
    return stop.value.code


def test_n_16_of_16_takes_all_and_relaxes_only_the_week_cap(tmp_path, capsys):
    assert run_select(tmp_path, pool16(), "--n", "16") == 0
    sel = json.loads((tmp_path / "selection.json").read_text(encoding="utf-8"))
    out = capsys.readouterr().out
    assert len(sel["chosen"]) == 16 and sorted(sel["chosen"]) == sorted(
        sel["walk_order"]
    )
    assert sel["chosen"] == sel["walk_order"]  # walk order
    assert sel["n"] == 16 and sel["tail"] == [] and sel["beyond_drawn"] == 0
    assert sel["relaxed"] == ["Q-WEEK-MAX"]
    assert (
        "chosen=16" in out and '["Q-WEEK-MAX"]' in out and "DECISION NEEDED" not in out
    )


def test_n_override_floor_is_the_pools_own_count(tmp_path):
    assert run_select(tmp_path, pool16(override=2), "--n", "16") == 0
    sel = json.loads((tmp_path / "selection.json").read_text(encoding="utf-8"))
    assert sel["floors"]["override"] == {"nominal": 6, "required": 2, "got": 2}
    assert "Q-FLOOR-OVERRIDE" not in sel["relaxed"] and sel["relaxed"] == ["Q-WEEK-MAX"]


def test_n_two_runs_give_byte_identical_selection(tmp_path):
    outs = []
    for name in ("a.json", "b.json"):
        assert run_select(tmp_path, pool16(override=2), "--n", "16", name=name) == 0
        outs.append((tmp_path / name).read_bytes())
    assert outs[0] == outs[1]


@pytest.mark.parametrize("bad", ["0", "17", "-1", "x"])
def test_n_out_of_range_exits_2_and_writes_nothing(tmp_path, bad):
    assert run_select(tmp_path, pool16(), "--n", bad) == 2
    assert not (tmp_path / "selection.json").exists()


def test_n_smaller_than_the_pool_takes_a_walk_prefix_and_lists_every_broken_quota():
    rows = [
        mk(i, binary=True, session="same", domain="tooling", issue=7, week="2026-W10")
        for i in range(14)
    ]
    sel = harvest.take_first(rows, 3, 13)
    assert sel["chosen"] == sel["walk_order"][:13] and sel["beyond_drawn"] == 1
    assert sel["relaxed"] == sorted(
        ["Q-BINARY-MAX", "Q-DOMAIN-MAX", "Q-ISSUE-MAX", "Q-SESSION-MAX", "Q-WEEK-MAX"]
    )  # no multi-option row in the pool, so that floor is 0 and not broken
    # a floor is listed when the taken set falls short of min(nominal, pool count)
    mixed = [mk(i, override=i < 8) for i in range(16)]
    assert harvest.relaxed_quotas(mixed[8:], mixed) == [
        "Q-FLOOR-MULTI",
        "Q-FLOOR-OVERRIDE",
    ]  # 8 taken < 10; 0 < 6


# ---- real transcript text must never crash the option parser (regression) ----


@pytest.mark.parametrize(
    "line",
    [
        "Option recommend: take the safer path",
        "option recommended - go with the first",
        "Option all: do everything",
        "option 123: three digits",
        "option _x: odd label",
        "Option AB) two letters",
        "- **Option recommend:** bold line",
    ],
)
def test_a_multi_character_word_after_option_is_skipped_not_a_crash(line):
    text = f"DECISION NEEDED: pick one\nA) first thing\nB) second thing\n{line}\n"
    options, recommended = harvest.parse_options(text)
    assert options == ["first thing", "second thing"]
    assert recommended is None


def test_single_letter_and_one_or_two_digit_option_labels_still_parse():
    text = "DECISION NEEDED: x\nOption A: alpha\nOption B: beta\nOption 3: gamma\n"
    options, _ = harvest.parse_options(text)
    assert options[:2] == ["alpha", "beta"]
    assert harvest._label_index("a") == 0 and harvest._label_index("12") == 11


@pytest.mark.parametrize("label", ["", "recommend", "123", "A1", "_", "ab", "\u00e9"])
def test_label_index_returns_minus_one_for_a_non_label(label):
    assert harvest._label_index(label) == -1


def test_parse_options_and_map_answer_never_raise_on_odd_lines():
    words = [
        "Option",
        "option",
        "A",
        "b",
        "7",
        "recommend",
        "all",
        ":",
        ".",
        ")",
        "-",
        "**",
    ]
    lines = [
        " ".join(a for a in (w1, w2, w3) if a)
        for w1 in words
        for w2 in words
        for w3 in ("", "text", "Option recommend:")
    ]
    body = "DECISION NEEDED: q\n" + "\n".join(lines)
    options, recommended = harvest.parse_options(body)
    for line in lines[:200]:
        harvest.map_answer(line, options)
    assert recommended is None or 0 <= recommended < len(options)


# ---- yes/no asks: `Yes: ..` and `No: ..` lines are two explicit options ----

YN_ASK = (
    "DECISION NEEDED: May the agent re-run the nightly job now?\n"
    "Yes: it re-runs the job and polls again.\n"
    "No: it waits until the next window.\n"
)


def test_a_yes_no_ask_gives_two_options_with_their_prefix():
    options, recommended = harvest.parse_options(YN_ASK)
    assert options == [
        "Yes: it re-runs the job and polls again.",
        "No: it waits until the next window.",
    ]
    assert recommended is None


@pytest.mark.parametrize(
    "ask",
    [
        "DECISION NEEDED: q?\n- Yes: do it now.\n- No: leave it.\n",
        "DECISION NEEDED: q?\n- **Yes:** do it now.\n- **No:** leave it.\n",
        "DECISION NEEDED: q?\n**Yes**: do it now.\n**No**: leave it.\n",
        "DECISION NEEDED: q?\nYES - do it now.\nNO - leave it.\n",
    ],
)
def test_yes_no_line_styles_are_read(ask):
    options, _ = harvest.parse_options(ask)
    assert [o.split(":")[0] for o in options] == ["Yes", "No"]


def test_a_recommended_tag_on_a_yes_no_line_is_kept_and_stripped():
    ask = "DECISION NEEDED: q?\nYes: do it now. (recommended)\nNo: leave it.\n"
    options, recommended = harvest.parse_options(ask)
    assert recommended == 0 and "recommended" not in options[0]


@pytest.mark.parametrize(
    "ask",
    [
        "DECISION NEEDED: q?\nYes: do it now.\n",
        "DECISION NEEDED: q?\nNo: leave it.\nYes: do it now.\n",
        "DECISION NEEDED: q?\nYes: a.\nYes: b.\nNo: c.\n",
        "DECISION NEEDED: q?\nYes it is fine and no it is not.\n",
    ],
)
def test_only_one_yes_then_one_no_counts_as_a_yes_no_ask(ask):
    options, _ = harvest.parse_options(ask)
    assert len(options) < 2


def test_a_lettered_ask_wins_over_the_yes_no_fallback():
    ask = "DECISION NEEDED: q?\nA) first\nB) second\nYes: x\nNo: y\n"
    options, _ = harvest.parse_options(ask)
    assert options == ["first", "second"]


@pytest.mark.parametrize(
    "answer, expected",
    [
        ("yes", 0),
        ("Yes, but wait for the green check first", 0),
        ("y", 0),
        ("no", 1),
        ("No. leave it", 1),
        ("n", 1),
    ],
)
def test_a_leading_yes_or_no_maps_to_its_option(answer, expected):
    options, _ = harvest.parse_options(YN_ASK)
    assert harvest.map_answer(answer, options) == expected


@pytest.mark.parametrize("answer", ["maybe later", "yesterday it ran", "nobody knows"])
def test_other_answers_do_not_map_to_a_yes_no_option(answer):
    options, _ = harvest.parse_options(YN_ASK)
    assert harvest.map_answer(answer, options) is None


def test_a_bare_yes_to_a_yes_no_ask_is_still_a_bare_go():
    assert "yes" in harvest._BARE and "no" in harvest._BARE


# ---------------------------------------------------------------- issue 1770


def _ask(tool_input) -> dict:
    block = {"type": "tool_use", "id": ["x"], "name": "AskUserQuestion"}
    return {
        "type": "assistant",
        "message": {"role": "assistant", "content": [{**block, "input": tool_input}]},
    }


def _bad_result(tool_id, text) -> dict:
    content = [{"type": "text", "text": text}]
    block = {"type": "tool_result", "tool_use_id": tool_id, "content": content}
    return {"type": "user", "message": {"role": "user", "content": [block]}}


BAD_SHAPES = [
    _ask({"questions": "which one?"}),
    _ask({"questions": 5}),
    _ask({"questions": ["which one?", {"question": "q", "options": 5}]}),
    _ask("text"),
    {"type": "assistant", "message": "text"},
    _bad_result(["x"], None),
    _bad_result("tu1", 5),
]


def test_badly_shaped_transcript_values_do_not_abort_the_harvest(roots, gh):
    rows, _ = one(roots, gh, [*BAD_SHAPES, *session()])
    assert len(rows) >= 1


@pytest.mark.parametrize("tool_id,text", [("tu1", None), ("tu1", 5), (["tu1"], "a")])
def test_a_badly_shaped_tool_result_is_read_without_a_crash(roots, gh, tool_id, text):
    asked = ask_tool([("Which way?", ["Left", "Right"])], 1)
    one(roots, gh, [asked, _bad_result(tool_id, text), *session()])
