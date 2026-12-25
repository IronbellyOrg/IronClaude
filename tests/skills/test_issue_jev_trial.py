"""Tests for scripts/jev_trial.py of the issue skill (issue 1728).

Offline: the Jev service is a fake on 127.0.0.1 and every run sits in a temporary
git repository, so no real trial folder is read or written.
"""

import hashlib
import importlib.util
import json
import os
import re
import socket
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py"
OWN = "https://github.com/IronbellyOrg/IronClaude.git"
URL = "https://github.com/IronbellyOrg/IronClaude/issues/{}"

_spec = importlib.util.spec_from_file_location("jev_trial", SCRIPT)
jev = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(jev)


def _git(cwd, *args):
    subprocess.run(["git", "-C", str(cwd), *args], check=True, capture_output=True)


@pytest.fixture(autouse=True)
def repo(tmp_path, monkeypatch):
    """Every test runs inside a temporary checkout of the trial repository."""
    path = tmp_path / "checkout"
    path.mkdir()
    _git(path, "init", "-q")
    _git(path, "remote", "add", "origin", OWN)
    monkeypatch.chdir(path)
    return path


def _record(number, body="Plain body.", url=None):
    return {
        "number": number,
        "id": 9000 + number,
        "title": f"Title {number}",
        "state": "OPEN",
        "url": url or URL.format(number),
        "body": body,
        "labels": [],
    }


def _draft(repo, records, description="Add a retry button.", name="draft"):
    draft = repo / name
    draft.mkdir()
    (draft / "candidates.json").write_text(json.dumps(records), encoding="utf-8")
    (draft / "description.md").write_text(
        f"# Description given to /sc:issue --create\n\n{description}\n",
        encoding="utf-8",
    )
    return draft


# --- the request ------------------------------------------------------------------


def _lines(count):
    return [(n, f"#{n} [OPEN] Line-{n}-mark") for n in range(1, count + 1)]


def _asked(request):
    """The issue numbers of one request, in the order they are asked."""
    return list(dict.fromkeys(int(q.split("_")[0][1:]) for q in request["questions"]))


def test_each_issue_line_sits_inside_each_of_its_four_questions():
    lines = _lines(70)
    bodies, withheld = jev.build_requests("New thing.", list(reversed(lines)))
    assert withheld == []
    parsed = [json.loads(body) for body in bodies]
    assert [len(_asked(p)) for p in parsed] == [32, 32, 6]
    for request in parsed:
        assert set(request) == {"model", "state", "questions"}
        assert request["model"] == jev.MODEL
        assert request["state"] == {"new_issue": "New thing."}
        assert len(request["questions"]) == 4 * len(_asked(request))
        for number in _asked(request):
            for name in jev.QUESTIONS:
                question = request["questions"][f"i{number}_{name}"]
                assert question["type"] == "noul"
                assert question["instructions"] == {
                    "existing_issue": dict(lines)[number],
                    "question": jev.QUESTIONS[name][0],
                }
    assert [n for p in parsed for n in _asked(p)] == list(range(1, 71))


def test_about_seven_hundred_issues_stay_under_the_limits():
    names = " ".join(f"some/long/folder/module_name_{n}.py" for n in range(8))
    records = [_record(n, body=names + " word" * 200) for n in range(1, 686)]
    for record in records:
        record["title"] = "title " * 40
    bodies, _ = jev.build_requests(
        "New thing.", [(r["number"], jev.entry_text(r)) for r in records]
    )
    total = sum(jev.estimate(len(body)) for body in bodies)
    assert 1_000_000 < total < jev.FILING_TOKENS == 2_000_000
    assert (jev.REQUEST_TOKENS, jev.QUESTION_TOKENS) == (60_000, 28_000)
    assert jev.over_limit(bodies) is False


def test_no_issue_gives_no_request():
    assert jev.build_requests("New thing.", []) == ([], [])


def test_the_question_wording_is_pinned():
    digest = hashlib.sha256(
        json.dumps(jev.QUESTIONS, sort_keys=True).encode("utf-8")
    ).hexdigest()
    assert digest == "74c4b6b8526fc877fa6648ea99d6a13edb0190c7a28c37caa84a536b4676ec2b"


def test_a_secret_like_line_is_withheld_and_the_rest_is_unchanged():
    lines = _lines(3)
    lines[1] = (2, "#2 [OPEN] password: hunter2hunter2")
    bodies, withheld = jev.build_requests("New thing.", lines)
    assert withheld == [2]
    request = json.loads(bodies[0])
    assert _asked(request) == [1, 3]
    asked = {q["instructions"]["existing_issue"] for q in request["questions"].values()}
    assert asked == {lines[0][1], lines[2][1]}
    assert b"hunter2hunter2" not in bodies[0]


@pytest.mark.parametrize(
    "constant", ["FILING_TOKENS", "REQUEST_TOKENS", "QUESTION_TOKENS"]
)
def test_each_size_limit_holds_at_the_limit_and_fails_one_above(monkeypatch, constant):
    bodies, _ = jev.build_requests("New thing.", _lines(40))
    parsed = [json.loads(body) for body in bodies]
    size = {
        "FILING_TOKENS": sum(jev.estimate(len(b)) for b in bodies),
        "REQUEST_TOKENS": max(jev.estimate(len(b)) for b in bodies),
        "QUESTION_TOKENS": max(
            jev.estimate(
                len(jev._dumps(p["state"]))
                + max(len(jev._dumps(q)) for q in p["questions"].values())
            )
            for p in parsed
        ),
    }[constant]
    before = list(bodies)
    monkeypatch.setattr(jev, constant, size)
    assert jev.over_limit(bodies) is False
    monkeypatch.setattr(jev, constant, size - 1)
    assert jev.over_limit(bodies) is True
    assert bodies == before  # nothing is ever cut


# --- the repository and the filing ------------------------------------------------


def test_only_the_trial_repository_gives_records(repo):
    draft = _draft(repo, [_record(1)])
    assert [r["number"] for r in jev.repo_records(draft)] == [1]
    _git(repo, "remote", "set-url", "origin", OWN.lower())
    assert jev.repo_records(draft) is not None
    for origin in (
        "https://github.com/IronbellyOrg/IronClaudeX.git",
        "https://github.com/Somebody/IronClaude.git",
        "https://gitlab.com/IronbellyOrg/IronClaude.git",
    ):
        _git(repo, "remote", "set-url", "origin", origin)
        assert jev.repo_records(draft) is None, origin
    _git(repo, "remote", "remove", "origin")
    assert jev.repo_records(draft) is None


def test_one_foreign_url_refuses_the_whole_list(repo):
    foreign = _record(2, url="https://github.com/Somebody/Else/issues/2")
    assert jev.repo_records(_draft(repo, [_record(1), foreign])) is None


def test_filing_id_ignores_the_heading_and_blank_lines():
    one = "# Description given to /sc:issue --create\n\nAdd a button.\nMore.\n"
    two = "# Another heading\nAdd a button.\n\n\nMore."
    assert jev.filing_id(one) == jev.filing_id(two)
    assert len(jev.filing_id(one)) == 16
    assert jev.filing_id(one) != jev.filing_id(one + "Changed.")


# --- the trial folder, the lock and the count -------------------------------------

LOADER = (
    "import importlib.util as u, sys\n"
    "from pathlib import Path\n"
    "s = u.spec_from_file_location('jev_trial', sys.argv[1])\n"
    "m = u.module_from_spec(s); s.loader.exec_module(m)\n"
    "print(m.create_record(Path(sys.argv[2]), sys.argv[3])[0])\n"
)


def _in_processes(store, filings):
    running = [
        subprocess.Popen(
            [sys.executable, "-c", LOADER, str(SCRIPT), str(store), filing],
            stdout=subprocess.PIPE,
            text=True,
        )
        for filing in filings
    ]
    return [process.communicate()[0].strip() for process in running]


def _commit(path):
    _git(path, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x",
         "--allow-empty")  # fmt: skip


def test_every_worktree_shares_the_main_checkout_folder(repo, tmp_path, monkeypatch):
    expected = repo / ".dev/issues/1728/jev-trial"
    assert jev.store_dir() == expected
    _commit(repo)
    linked = tmp_path / "linked"
    _git(repo, "worktree", "add", "-q", str(linked))
    monkeypatch.chdir(linked)
    assert jev.store_dir() == expected


def test_no_folder_without_a_main_checkout(tmp_path, monkeypatch):
    bare = tmp_path / "bare.repo"
    _git(tmp_path, "init", "-q", "--bare", str(bare))
    monkeypatch.chdir(bare)
    assert jev.store_dir() is None


def test_records_are_private_and_the_folder_is_ignored(tmp_path):
    store = tmp_path / "store"
    assert jev.create_record(store, "a" * 16) == ("counted", 1)
    assert (store / ".gitignore").read_text() == "*\n"
    path = jev.record_path(store, "a" * 16)
    assert path.stat().st_mode & 0o777 == 0o600
    assert list(path.parent.iterdir()) == [path]  # no temporary file left
    record = jev.read_record(path)
    assert set(record["today"]) == set(jev.TODAY_FIELDS)
    assert set(record["jev"]) == {"status", "reason", *jev.JEV_FIELDS}
    assert set(record["today"].values()) == {"unavailable"}


def test_thirty_processes_leave_exactly_twenty_records(tmp_path):
    store = tmp_path / "store"
    outcomes = _in_processes(store, [f"{n:016x}" for n in range(30)])
    assert sorted(set(outcomes)) == ["counted", "full"]
    assert outcomes.count("counted") == 20
    records = jev.read_records(store)
    assert [r["position"] for r in records] == list(range(1, 21))
    assert _in_processes(store, ["f" * 16]) == ["full"]


def test_the_same_filing_is_counted_once(tmp_path):
    store = tmp_path / "store"
    assert sorted(_in_processes(store, ["a" * 16] * 5)) == (
        ["already counted"] * 4 + ["counted"]
    )
    assert jev.create_record(store, "a" * 16) == ("already counted", None)
    assert len(jev.read_records(store)) == 1


def test_a_removed_record_never_gives_two_filings_one_position(tmp_path):
    store = tmp_path / "store"
    assert jev.create_record(store, "a" * 16) == ("counted", 1)
    assert jev.create_record(store, "b" * 16) == ("counted", 2)
    jev.record_path(store, "a" * 16).unlink()  # another project's filing is removed
    assert jev.create_record(store, "c" * 16) == ("counted", 1)
    assert [(r["id"], r["position"]) for r in jev.read_records(store)] == [
        ("c" * 16, 1),
        ("b" * 16, 2),
    ]


def test_a_held_lock_gives_up_in_about_two_seconds(tmp_path):
    store = tmp_path / "store"
    jev.create_record(store, "a" * 16)
    with jev.locked(store) as held:
        assert held
        start = time.monotonic()
        assert jev.create_record(store, "b" * 16) == ("skipped", None)
        assert 1.5 < time.monotonic() - start < 4


def test_without_a_file_lock_nothing_is_recorded(tmp_path, monkeypatch):
    monkeypatch.setattr(jev, "fcntl", None)
    store = tmp_path / "store"
    assert jev.create_record(store, "a" * 16) == ("skipped", None)
    assert not store.exists()


def test_a_stale_record_reads_as_did_not_finish_and_stays_unwritten(tmp_path):
    store = tmp_path / "store"
    jev.create_record(store, "a" * 16)
    assert jev.update_record(store, "a" * 16, {"estimated_tokens": 5})
    path = jev.record_path(store, "a" * 16)
    record = json.loads(path.read_text())
    record["started"] -= jev.STALE_SECONDS + 1
    jev.write_json(path, record)
    before = path.read_bytes()
    read = jev.read_record(path)["jev"]
    assert (read["status"], read["reason"]) == ("not_run", "did_not_finish")
    assert jev.update_record(store, "a" * 16, {"status": "ok"}) is False
    assert path.read_bytes() == before


def test_a_finished_record_and_a_reported_trial_are_never_written(tmp_path):
    store = tmp_path / "store"
    jev.create_record(store, "a" * 16)
    jev.create_record(store, "b" * 16)
    assert jev.update_record(store, "a" * 16, {"status": "ok"}, {"issues": 3})
    assert jev.update_record(store, "a" * 16, {"status": "not_run"}) is False
    (store / jev.REPORT_NAME).write_text("done")
    assert jev.update_record(store, "b" * 16, {"status": "ok"}) is False
    assert jev.create_record(store, "c" * 16) == ("full", None)


def test_only_a_check_with_joined_rulings_counts(tmp_path):
    assert jev.counts(tmp_path) is False
    (tmp_path / "related-issues.md").write_text("")
    assert jev.counts(tmp_path) is True


# --- the sender ------------------------------------------------------------------

KEY = "test-key-0123456789abcdef"


def _good(request, score=0.1, **changes):
    body = {
        "model": jev.MODEL,
        "usage": {"input_tokens": 1000, "output_tokens": 100},
        "answers": {qid: {"noul": score} for qid in request["questions"]},
    }
    body.update(changes)
    return 200, json.dumps(body).encode(), {}


class Fake:
    """A Jev service on 127.0.0.1. ``answer(n, request)`` gives (status, body, headers)."""

    def __init__(self):
        self.requests, self.paths, self.auth = [], [], []
        self.answer = lambda _n, request: _good(request)
        self.release = None  # set to an Event to hold every reply


@pytest.fixture
def fake(monkeypatch):
    service = Fake()

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            request = json.loads(
                self.rfile.read(int(self.headers["Content-Length"])) or b"{}"
            )
            service.requests.append(request)
            service.paths.append(self.path)
            service.auth.append(self.headers["Authorization"])
            if service.release:
                service.release.wait(20)
            result = service.answer(len(service.requests), request)
            if callable(result):  # a reply written by hand, for broken transfers
                try:
                    result(self.wfile)
                except OSError:
                    pass
                return
            status, body, headers = result
            self.send_response(status)
            for name, value in headers.items():
                self.send_header(name, value)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            try:
                self.wfile.write(body)
            except OSError:
                pass

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, args=(0.05,), daemon=True).start()
    service.url = f"http://127.0.0.1:{server.server_port}/v1/systemone"
    monkeypatch.setenv("JEV_API_URL", service.url)
    monkeypatch.setenv("JEV_API_KEY", KEY)
    yield service
    if service.release:
        service.release.set()
    server.shutdown()
    server.server_close()


def _job(tmp_path, issues=70, filing="a" * 16):
    """A counted record and the job that fills it."""
    store = tmp_path / "store"
    jev.create_record(store, filing)
    bodies, _ = jev.build_requests("New thing.", _lines(issues))
    return SimpleNamespace(
        store=store,
        job={
            "store": str(store),
            "filing": filing,
            "bodies": [body.decode() for body in bodies],
        },
        read=lambda: jev.read_record(jev.record_path(store, filing))["jev"],
    )


def test_a_good_reply_stores_scores_list_and_figures(tmp_path, fake):
    def answer(_n, request):
        status, body, headers = _good(request)
        data = json.loads(body)
        for qid, value in (("i1_needs_existing", 0.23), ("i2_same_code", 0.22)):
            if qid in data["answers"]:
                data["answers"][qid]["noul"] = value
        return status, json.dumps(data).encode(), headers

    fake.answer = answer
    case = _job(tmp_path)
    jev.run_job(case.job)
    got = case.read()
    assert (got["status"], got["reason"], got["model"]) == ("ok", None, jev.MODEL)
    assert len(fake.requests) == got["requests_sent"] == 3
    assert fake.auth == [f"Bearer {KEY}"] * 3
    assert len(got["scores"]) == 70
    assert got["scores"]["1"] == [0.1, 0.1, 0.23, 0.1]
    assert got["list"] == [1]  # at the limit is on the list, 0.22 is not
    assert (got["input_tokens"], got["output_tokens"]) == (3000, 300)
    assert got["cost_usd"] == pytest.approx(3000 * 0.042 / 1_000_000)
    assert got["seconds"] >= 0


def test_the_stored_list_is_cut_at_the_saved_limit(tmp_path, fake):
    def answer(_n, request):
        status, body, headers = _good(request)
        data = json.loads(body)
        data["answers"]["i1_same_code"]["noul"] = 0.3
        data["answers"]["i2_same_code"]["noul"] = 0.6
        return status, json.dumps(data).encode(), headers

    fake.answer = answer
    case = _job(tmp_path, issues=3)
    jev.run_job(case.job)
    assert case.read()["list"] == [1, 2]  # no settings file: the code's 0.23
    jev.write_json(case.store / "config.json", {"limit": 0.5})
    other = _job(tmp_path, issues=3, filing="b" * 16)
    jev.run_job(other.job)
    assert other.read()["list"] == [2]


@pytest.mark.parametrize(
    ("url", "key", "reason"),
    [
        ("", KEY, "no_key"),
        ("http://127.0.0.1:9/x", "", "no_key"),
        ("http://example.com/x", KEY, "unsafe_address"),
        ("http://8.8.8.8/x", KEY, "unsafe_address"),
        ("http://169.254.1.1/x", KEY, "unsafe_address"),
        ("http://localhost/x", KEY, "unsafe_address"),
        ("http://127.0.0.1@evil.example/x", KEY, "unsafe_address"),
        ("ftp://127.0.0.1/x", KEY, "unsafe_address"),
        ("http://127.0.0.1:port/x", KEY, "unsafe_address"),
    ],
)
def test_no_key_or_unsafe_address_sends_nothing(
    tmp_path, fake, monkeypatch, url, key, reason
):
    monkeypatch.setenv("JEV_API_URL", url)
    monkeypatch.setenv("JEV_API_KEY", key)
    monkeypatch.setattr(jev, "post", lambda *a: pytest.fail("sent"))
    case = _job(tmp_path)
    jev.run_job(case.job)
    got = case.read()
    assert (got["status"], got["reason"], got["requests_sent"]) == (
        "not_run",
        reason,
        0,
    )
    for name in ("input_tokens", "output_tokens", "cost_usd", "seconds", "list"):
        assert got[name] == "unavailable", name
    assert fake.requests == []


@pytest.mark.parametrize(
    "url",
    [
        "https://api.example.com/x",
        "http://10.1.2.3/x",
        "http://172.16.0.9:8080/x",
        "http://192.168.1.2/x",
        "http://127.0.0.1:1/x",
        "http://100.101.102.103/x",
        "http://[::1]:8/x",
        "http://[fd00::1]/x",
    ],
)
def test_addresses_that_may_receive_the_key(url):
    assert jev.refusal(url, KEY) is None


def _usage(**counts):
    return lambda request: _good(request, usage=counts)


def _answers(change):
    def reply(request):
        status, body, headers = _good(request)
        data = json.loads(body)
        change(data["answers"], next(iter(request["questions"])))
        return status, json.dumps(data).encode(), headers

    return reply


@pytest.mark.parametrize(
    ("reply", "reason", "tokens"),
    [
        (lambda r: (402, b"pay", {}), "http_402", 1000),
        (lambda r: (429, b"slow", {"Retry-After": "1"}), "http_429", 1000),
        (lambda r: (529, b"busy", {}), "http_529", 1000),
        (lambda r: (302, b"", {"Location": "/elsewhere"}), "http_302", 1000),
        (lambda r: (200, b"not json", {}), "bad_reply", 1000),
        (lambda r: (200, json.dumps({"model": jev.MODEL}).encode(), {}),
         "bad_reply", 1000),
        (_usage(input_tokens=1000.5, output_tokens=100), "bad_reply", 1000),
        (_usage(input_tokens=1000, output_tokens="100"), "bad_reply", 1000),
        (_usage(input_tokens=True, output_tokens=100), "bad_reply", 1000),
        (_usage(input_tokens=-1, output_tokens=100), "bad_reply", 1000),
        (_usage(input_tokens=1000), "bad_reply", 1000),
        (lambda r: _good(r, model="jev-2"), "bad_reply", 2000),
        (_answers(lambda answers, qid: answers.pop(qid)), "bad_reply", 2000),
        (_answers(lambda answers, qid: answers[qid].update(noul=1.01)),
         "bad_reply", 2000),
        (_answers(lambda answers, qid: answers[qid].update(noul="0.5")),
         "bad_reply", 2000),
    ],
)  # fmt: skip
def test_the_first_failure_ends_the_filing(tmp_path, fake, reply, reason, tokens):
    fake.answer = lambda n, request: _good(request) if n == 1 else reply(request)
    case = _job(tmp_path)  # three bodies; the second fails
    jev.run_job(case.job)
    got = case.read()
    assert (got["status"], got["reason"]) == ("not_run", reason)
    assert len(fake.requests) == got["requests_sent"] == 2
    assert "/elsewhere" not in fake.paths
    assert got["input_tokens"] == tokens  # what was reported is kept
    assert got["list"] == got["scores"] == "unavailable"


def test_a_slow_reply_is_a_timeout(tmp_path, fake, monkeypatch):
    monkeypatch.setattr(jev, "REQUEST_SECONDS", 0.2)

    def slow(_n, request):
        time.sleep(0.6)
        return _good(request)

    fake.answer = slow
    case = _job(tmp_path)
    jev.run_job(case.job)
    got = case.read()
    assert (got["reason"], got["requests_sent"]) == ("timeout", 1)
    assert got["input_tokens"] == got["cost_usd"] == "unavailable"


def test_headers_that_trickle_in_are_cut_off(tmp_path, fake, monkeypatch):
    monkeypatch.setattr(jev, "REQUEST_SECONDS", 0.5)

    def trickle(out):
        out.write(b"HTTP/1.1 200 OK\r\n")
        for _ in range(30):  # each pause is shorter than the socket timeout
            time.sleep(0.2)
            out.write(b"X-Wait: 1\r\n")

    fake.answer = lambda _n, _request: trickle
    case = _job(tmp_path, issues=3)
    start = time.monotonic()
    jev.run_job(case.job)
    assert time.monotonic() - start < 3
    assert (case.read()["reason"], case.read()["requests_sent"]) == ("timeout", 1)


def test_a_reply_cut_off_partway_is_a_network_error(tmp_path, fake):
    def cut(out):
        out.write(b"HTTP/1.1 200 OK\r\nContent-Length: 500\r\n\r\npartial!!")

    fake.answer = lambda _n, _request: cut
    case = _job(tmp_path, issues=3)
    jev.run_job(case.job)
    assert (case.read()["reason"], case.read()["requests_sent"]) == ("network", 1)


UNDECLARED = b"HTTP/1.1 200 OK\r\nConnection: close\r\n\r\n"  # no length, not chunked


def test_a_cut_off_reply_of_undeclared_length_is_a_network_error(tmp_path, fake):
    def cut(out):  # ends inside a two-byte character when the connection closes
        out.write(UNDECLARED + b'{"model": "Reply-mark \xc3')

    fake.answer = lambda _n, _request: cut
    case = _job(tmp_path, issues=3)
    jev.run_job(case.job)
    assert (case.read()["reason"], case.read()["requests_sent"]) == ("network", 1)
    stored = b"".join(p.read_bytes() for p in case.store.rglob("*") if p.is_file())
    assert b"Reply-mark" not in stored


def test_a_complete_reply_of_undeclared_length_is_still_read(tmp_path, fake):
    def whole(request):
        return lambda out: out.write(UNDECLARED + _good(request)[1])

    fake.answer = lambda _n, request: whole(request)
    case = _job(tmp_path, issues=3)
    jev.run_job(case.job)
    assert (case.read()["status"], case.read()["requests_sent"]) == ("ok", 1)


def test_a_network_error_is_not_run(tmp_path, fake, monkeypatch):
    with socket.socket() as free:
        free.bind(("127.0.0.1", 0))
        port = free.getsockname()[1]
    monkeypatch.setenv("JEV_API_URL", f"http://127.0.0.1:{port}/x")
    case = _job(tmp_path)
    jev.run_job(case.job)
    assert (case.read()["reason"], case.read()["requests_sent"]) == ("network", 1)


def test_plain_http_ignores_any_proxy(tmp_path, fake, monkeypatch):
    for name in ("http_proxy", "HTTP_PROXY", "all_proxy"):
        monkeypatch.setenv(name, "http://127.0.0.1:1")
    for name in ("no_proxy", "NO_PROXY"):
        monkeypatch.delenv(name, raising=False)
    case = _job(tmp_path, issues=3)
    jev.run_job(case.job)
    assert case.read()["status"] == "ok"


def test_thirty_seconds_a_request_and_three_hundred_a_filing(monkeypatch):
    clock = [0.0]
    monkeypatch.setattr(jev, "time", SimpleNamespace(monotonic=lambda: clock[0]))
    bodies, _ = jev.build_requests("New thing.", _lines(200))
    limits = []

    def send(body, timeout):
        limits.append(timeout)
        clock[0] += 90
        return _good(json.loads(body))[1]

    got = jev.send_all(bodies, send)
    assert limits == [30, 30, 30, 30]
    assert (got["reason"], got["requests_sent"]) == ("timeout", 4)


def test_an_echoed_key_and_issue_text_reach_no_file_or_output(tmp_path, fake):
    fake.answer = lambda n, request: (500, f"{KEY} Line-1-mark".encode(), {})
    case = _job(tmp_path, issues=3)
    ran = subprocess.run(
        [sys.executable, str(SCRIPT), "send"],
        input=json.dumps(case.job),
        capture_output=True,
        text=True,
        env=dict(os.environ),
    )
    assert (ran.returncode, ran.stdout, ran.stderr) == (0, "", "")
    assert case.read()["reason"] == "http_500"
    stored = b"".join(p.read_bytes() for p in case.store.rglob("*") if p.is_file())
    assert KEY.encode() not in stored
    assert b"Line-1-mark" not in stored


def test_the_switch_on_check_result_goes_to_check_json(tmp_path, fake):
    store = tmp_path / "store"
    store.mkdir()
    pending = {"status": "pending", "reason": None, "started": time.time(),
               "own_number": 1, "usage": {}}  # fmt: skip
    jev.write_json(store / "check.json", pending)
    bodies, _ = jev.build_requests("New thing.", _lines(3))
    job = {"store": str(store), "check": True, "bodies": [bodies[0].decode()]}
    jev.run_job(job)
    check = json.loads((store / "check.json").read_text())
    assert check["status"] == "passed"
    assert check["usage"] == {"input_tokens": 1000, "output_tokens": 100}
    assert not (store / "records").exists()


# --- today's figures and the report ----------------------------------------------


def _ruling(number, kind):
    return f"| #{number} | {kind} | - | - | - |"


def _checked(draft, shortlist, rulings, screened=30, judged=70):
    """Add the files today's check leaves behind, with known file times."""
    rows = [_ruling(n, k) for n, k in rulings] or ["| None | None | none | | |"]
    files = {
        "index-1.txt": ("#1 [OPEN] one\n", 1000),
        "group-1.md": ("group text\n", 1000 + screened),
        "shortlist.json": (
            json.dumps([{"number": n, "id": n, "state": "OPEN"} for n in shortlist]),
            1000 + screened,
        ),
        "related-issues.md": (
            "## Rulings\n\n" + "\n".join(rows) + "\n\n## Recommendation\n\nNone\n",
            1000 + screened + judged,
        ),
    }
    for name, (text, stamp) in files.items():
        (draft / name).write_text(text, encoding="utf-8")
        os.utime(draft / name, (stamp, stamp))
    return draft


def test_today_reads_the_figures_of_a_checked_draft(repo):
    draft = _draft(repo, [_record(n) for n in range(1, 6)])
    _checked(draft, [4, 2, 3], [(2, "Duplicate"), (3, "Overlap"), (4, "Related")])
    before = {p.name: p.read_bytes() for p in draft.iterdir()}
    assert jev.today(draft) == {
        "issues": 5,
        "screen_parts": 1,
        "judge_groups": 1,
        "shortlist": [2, 3, 4],
        "duplicate": [2],
        "overlap": [3],
        "characters_handed_over": len("#1 [OPEN] one\ngroup text\n"),
        "screen_seconds": 30.0,
        "judge_seconds": 70.0,
        "tokens": "unavailable",
        "cost_usd": "unavailable",
    }
    assert before == {p.name: p.read_bytes() for p in draft.iterdir()}


def test_today_marks_what_it_cannot_read_as_unavailable(tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()
    assert set(jev.today(empty).values()) == {"unavailable"}


def _fill(store, position, status="not_run", reason="no_key", jev_=None, today_=None):
    filing = f"{position:016x}"
    jev.create_record(store, filing)
    fields = {"status": status, "reason": reason, **(jev_ or {})}
    assert jev.update_record(store, filing, fields, today_)


def _scored(scores, seconds, tokens, withheld=()):
    listed = sorted(int(n) for n, s in scores.items() if max(s) >= jev.LIMIT)
    return {
        "scores": scores,
        "list": listed,
        "withheld": list(withheld),
        "seconds": seconds,
        "input_tokens": tokens,
        "output_tokens": tokens // 10,
        "cost_usd": tokens * jev.USD_PER_MTOK / 1_000_000,
    }


def _four(best):
    return [0.01, best, 0.01, 0.01]


def _twenty(store):
    """Two usable filings, one failed with a Duplicate, seventeen without a key."""
    first = {"2": _four(0.5), "5": _four(0.3), "3": _four(0.12), "4": _four(0.05)}
    _fill(store, 1, "ok", None, _scored(first, 10.0, 1000),
          {"duplicate": [2], "overlap": [3], "shortlist": [2, 3, 4], "issues": 5,
           "screen_seconds": 30.0, "judge_seconds": 70.0})  # fmt: skip
    second = {"4": _four(0.25), "2": _four(0.01)}
    _fill(store, 2, "ok", None, _scored(second, 20.0, 3000, withheld=[9]),
          {"duplicate": [], "overlap": [4, 9], "shortlist": [4, 9], "issues": 5,
           "screen_seconds": 50.0, "judge_seconds": 90.0})  # fmt: skip
    _fill(store, 3, "not_run", "http_402", {"input_tokens": 500, "cost_usd": 0.000021},
          {"duplicate": [2], "overlap": [], "shortlist": [2]})  # fmt: skip
    for position in range(4, 21):
        _fill(store, position)


def test_the_report_names_its_rules_and_its_figures_match(tmp_path):
    store = tmp_path / "store"
    store.mkdir()
    settings = {"model": jev.MODEL, "limit": 0.23, "target": 20}
    jev.write_json(store / "config.json", {**settings, "readings": ["Reading one."]})
    _twenty(store)
    assert jev.maybe_report(store)
    text = (store / "comparison.md").read_text()
    for line in (
        "- Usable filings (Jev ran): 2 of 20",
        "- Not run, by reason: http_402 1, no_key 17",
        "- Reading one.",
        "Rules: coverage counts only filings where Jev ran",
        "- Duplicate rulings on Jev's list: 1 of 1",
        "- Overlap rulings on Jev's list: 1 of 2",
        "- Total: 2 of 3",
        "- filing 2: #9 (Overlap)",
        "- filing 1: #3 (Overlap), highest score 0.12, rank 3 of 4",
        "| 1 | ok | 2 | 3 | 5 | 1 of 2 | 10.0 | 30 | 70 | 1000 | 100 | 0.0000 |",
        "Jev, was to score every issue sent to it",
        "- Jev output tokens, all filings: 400 (known for 2 of 20)",
        "- Jev cost USD (list price), all filings: at least 0.0002 "
        "(complete for 2 of 20, partial for 1)",
        "| 3 | not run: http_402 | unavailable | 1 | unavailable | not counted |",
        "- Jev list length: median 1.5, smallest 1, largest 2",
        "- Today's shortlist length: median 2.5, smallest 2, largest 3",
        "- Jev seconds: median 15.0",
        "- Today's screen seconds: median 40.0",
        "- Today's judges seconds: median 80.0",
        "- Jev input tokens, all filings: at least 4500 "
        "(complete for 2 of 20, partial for 1)",
        "- Today's tokens and cost: unavailable",
        "looked at afterwards, not a test",
        "| 0.1 | 1 of 1 | 2 of 2 | 3 of 3 | median 2, smallest 1, largest 3 |",
        "| 0.15 | 1 of 1 | 1 of 2 | 2 of 3 |",
        "| 0.23 | 1 of 1 | 1 of 2 | 2 of 3 |",
        "| 0.35 | 1 of 1 | 0 of 2 | 1 of 3 |",
        "none is marked as met",
        "- A check that stopped before its rulings were joined is not counted.",
        "- The request form was tested only on issue pairs already seen, not on new "
        "filings.",
    ):
        assert line in text, line
    rows = [x.split("|")[1].strip() for x in text.splitlines() if x.startswith("| ")]
    assert [x for x in rows if x.isdigit()] == [str(n) for n in range(1, 21)]


def test_the_report_uses_the_saved_score_limit(tmp_path):
    store = tmp_path / "store"
    scores = {"2": _four(0.6), "3": _four(0.3)}
    _fill(store, 1, "ok", None, _scored(scores, 10.0, 1000),
          {"duplicate": [2], "overlap": [3], "shortlist": [2, 3], "issues": 5})  # fmt: skip
    records = jev.read_records(store)
    low, high = (jev.report_text(records, {"limit": at}) for at in (0.23, 0.5))
    assert "- Total: 2 of 2" in low and "- Total: 1 of 2" in high
    assert "Every miss:\n- none" in low
    assert "- filing 1: #3 (Overlap), highest score 0.3, rank 2 of 2" in high
    assert "| 1 | ok | 2 | 2 | 5 | 2 of 2 |" in low
    assert "| 1 | ok | 2 | 2 | 5 | 1 of 2 |" in high
    assert "| 0.5 | 1 of 1 | 0 of 1 | 1 of 2 |" in high and "| 0.5 |" not in low
    assert "score limit 0.23," in low and "score limit 0.5," in high
    figures = low.split("## Coverage")[1]
    for unusable in ({}, {"limit": "text"}, {"limit": 1.5}, {"limit": True}):
        text = jev.report_text(records, unusable)
        assert text.split("## Coverage")[1] == figures
        assert f"score limit {jev.LIMIT}," in text  # the limit the figures used


def test_partial_token_and_cost_figures_are_named_apart(tmp_path):
    store = tmp_path / "store"
    for position in range(1, 20):
        _fill(store, position, "ok", None, _scored({"2": _four(0.5)}, 10.0, 1000))
    failed = {"input_tokens": 500, "output_tokens": 50, "cost_usd": 0.0005}
    _fill(store, 20, "not_run", "http_500", failed)  # its first request succeeded
    text = jev.report_text(jev.read_records(store), {})
    tail = "(complete for 19 of 20, partial for 1)"
    for line in (
        f"- Jev input tokens, all filings: at least 19500 {tail}",
        f"- Jev output tokens, all filings: at least 1950 {tail}",
        f"- Jev cost USD (list price), all filings: at least 0.0013 {tail}",
    ):
        assert line in text, line


def test_no_usable_filing_cannot_be_judged(tmp_path):
    store = tmp_path / "store"
    for position in range(1, 21):
        _fill(store, position, today_={"duplicate": [2], "overlap": []})
    assert jev.maybe_report(store)
    text = (store / "comparison.md").read_text()
    assert "- Duplicate rulings on Jev's list: cannot be judged" in text
    assert "- Total: cannot be judged" in text


def test_the_report_waits_for_twenty_finished_records_and_is_written_once(tmp_path):
    store = tmp_path / "store"
    for position in range(1, 20):
        _fill(store, position)
    assert jev.maybe_report(store) is False
    jev.create_record(store, f"{20:016x}")
    assert jev.maybe_report(store) is False  # still running
    assert not (store / "comparison.md").exists()
    path = jev.record_path(store, f"{20:016x}")
    record = json.loads(path.read_text())
    record["started"] -= jev.STALE_SECONDS + 1  # its sender was killed
    jev.write_json(path, record)
    assert jev.maybe_report(store)
    first = (store / "comparison.md").read_bytes()
    assert b"did_not_finish 1" in first
    path.unlink()
    assert jev.maybe_report(store)
    assert (store / "comparison.md").read_bytes() == first
    assert not list(store.glob("*.tmp"))


def test_a_write_killed_midway_leaves_no_partial_report(tmp_path):
    store = tmp_path / "store"
    for position in range(1, 21):
        _fill(store, position)
    kill_at_the_link = LOADER.replace(
        "print(m.create_record(Path(sys.argv[2]), sys.argv[3])[0])",
        "import os\nm.os.link = lambda *a: os._exit(9)\nm.maybe_report(Path(sys.argv[2]))",
    )
    killed = subprocess.run(
        [sys.executable, "-c", kill_at_the_link, str(SCRIPT), str(store)]
    )
    assert killed.returncode == 9
    assert not (store / "comparison.md").exists()
    assert jev.maybe_report(store)
    assert "## Totals" in (store / "comparison.md").read_text()


def test_the_sender_that_finishes_the_twentieth_record_reports(tmp_path, fake):
    store = tmp_path / "store"
    for position in range(1, 20):
        _fill(store, position)
    case = _job(tmp_path, issues=3)
    jev.run_job(case.job)
    text = (store / "comparison.md").read_text()
    assert "- Usable filings (Jev ran): 1 of 20" in text


def test_the_report_command_prints_the_count_then_the_path(capsys):
    store = jev.store_dir()
    jev.create_record(store, f"{1:016x}")
    assert jev.main(["report"]) == 0
    assert capsys.readouterr().out == "1 of 20 recorded, 1 still running\n"
    assert jev.update_record(store, f"{1:016x}", {"status": "not_run", "reason": "x"})
    for position in range(2, 21):
        _fill(store, position)
    assert jev.main(["report"]) == 0
    assert capsys.readouterr().out == f"{store / 'comparison.md'}\n"


# --- the command run during a filing ---------------------------------------------

LINE = re.compile(
    r"jev trial: off|skipped|already counted|full(; report: \S+)?"
    r"|filing \d+ of 20, \d+ not run(; this one not run: \w+)?(; report: \S+)?"
    r"|filing \d+ of 20(, \d+ not run)?(; this one not run: \w+)?"
    r"; count unavailable: error_\w+"
    r"|filing \d+ of 20; this one not run: \w+; not recorded"
)


@pytest.fixture
def armed(repo):
    """The trial switched on in the temporary checkout."""
    store = jev.store_dir()
    store.mkdir(parents=True)
    jev.write_json(store / "config.json", {"model": jev.MODEL, "limit": jev.LIMIT})
    return store


def _filing(repo, records=None, description="Add a button.", name="draft"):
    records = records or [_record(n) for n in range(1, 6)]
    draft = _draft(repo, records, description, name)
    return _checked(draft, [2, 3], [(2, "Duplicate"), (3, "Overlap")])


def _start(draft, capsys):
    capsys.readouterr()
    assert jev.main(["start", "--draft", str(draft)]) == 0
    out = capsys.readouterr().out
    assert out.endswith("\n") and out.count("\n") == 1
    assert LINE.fullmatch(out[:-1]), out
    return out[:-1]


def _wait(store, description="Add a button."):
    path = jev.record_path(store, jev.filing_id(description))
    for _ in range(500):
        record = jev.read_record(path)
        if record["jev"]["status"] != "started":
            return record
        time.sleep(0.02)
    pytest.fail("the sender never finished")


def _records_of(store):
    return list((store / "records").glob("*.json"))


def test_off_without_settings_and_skipped_without_rulings(repo, fake, capsys):
    draft = _filing(repo)
    assert _start(draft, capsys) == "jev trial: off"
    store = jev.store_dir()
    store.mkdir(parents=True)
    jev.write_json(store / "config.json", {})
    (draft / "related-issues.md").unlink()
    assert _start(draft, capsys) == "skipped"
    assert _records_of(store) == [] and fake.requests == []


def test_a_filing_is_recorded_with_todays_figures(repo, armed, fake, capsys):
    draft = _filing(repo)
    expected = jev.today(draft)
    assert _start(draft, capsys) == "filing 1 of 20, 0 not run"
    draft.rename(repo / "renamed")
    record = _wait(armed)
    assert record["today"] == expected
    assert record["today"]["tokens"] == record["today"]["cost_usd"] == "unavailable"
    assert record["today"]["duplicate"] == [2]
    got = record["jev"]
    assert (got["status"], got["requests_planned"], got["requests_sent"]) == (
        "ok",
        1,
        1,
    )
    bodies, _ = jev.build_requests(
        "Add a button.", [(n, jev.entry_text(_record(n))) for n in range(1, 6)]
    )
    assert got["estimated_tokens"] == jev.estimate(len(bodies[0]))
    assert fake.requests == [json.loads(bodies[0])]
    assert got["withheld"] == []


def test_figures_that_could_not_be_saved_send_nothing(
    repo, armed, fake, capsys, monkeypatch
):
    real, sent = jev.update_record, []

    def busy(store, filing, fields, today=None):  # the lock is busy for one save
        if today and "status" not in fields:
            return False
        return real(store, filing, fields, today)

    monkeypatch.setattr(jev, "update_record", busy)
    monkeypatch.setattr(jev, "launch", sent.append)  # the sender is another process
    draft = _filing(repo)
    expected = jev.today(draft)
    line = _start(draft, capsys)
    assert [job["filing"] for job in sent] == [] and fake.requests == []
    assert line == "filing 1 of 20, 1 not run; this one not run: not_saved"
    record = _wait(armed)
    got = record["jev"]
    assert (got["status"], got["reason"]) == ("not_run", "not_saved")
    assert (got["requests_planned"], got["requests_sent"]) == (1, 0)
    assert record["today"] == expected


@pytest.mark.parametrize("reason", ["no_key", "not_saved"])
def test_a_reason_that_could_not_be_saved_is_not_counted(
    repo, armed, fake, capsys, monkeypatch, reason
):
    if reason == "no_key":
        monkeypatch.delenv("JEV_API_KEY")
    monkeypatch.setattr(jev, "update_record", lambda *_: False)  # the lock stays busy
    monkeypatch.setattr(jev, "launch", lambda _job: pytest.fail("nothing is sent"))
    line = _start(_filing(repo), capsys)
    assert line == f"filing 1 of 20; this one not run: {reason}; not recorded"
    record = json.loads(_records_of(armed)[0].read_text())
    assert record["jev"]["status"] == "started" and fake.requests == []


def _every_field(record):
    assert set(record) == {"id", "started", "position", "today", "jev"}
    assert set(record["today"]) == set(jev.TODAY_FIELDS)
    assert set(record["jev"]) == {"status", "reason", *jev.JEV_FIELDS}


def _unknown(record, *names):
    for name in names:
        assert record["jev"][name] == "unavailable", name


def test_no_key_is_counted_and_every_field_is_filled(
    repo, armed, fake, capsys, monkeypatch
):
    monkeypatch.delenv("JEV_API_KEY")
    records = [_record(1), _record(2, body="password: hunter2hunter2")]
    records[1]["title"] = "password: hunter2hunter2"
    draft = _filing(repo, records)
    expected = jev.today(draft)
    line = _start(draft, capsys)
    assert line == "filing 1 of 20, 1 not run; this one not run: no_key"
    draft.rename(repo / "renamed")
    record = _wait(armed)
    _every_field(record)
    assert record["today"] == expected
    got = record["jev"]
    assert (got["requests_planned"], got["requests_sent"]) == (1, 0)
    assert got["withheld"] == [2] and got["estimated_tokens"] > 0
    _unknown(record, "model", "input_tokens", "output_tokens", "cost_usd", "seconds")
    _unknown(record, "scores", "list")
    assert fake.requests == []


def test_an_ok_filing_sends_every_issue_but_the_secret_one(repo, armed, fake, capsys):
    records = [_record(n) for n in range(1, 6)]
    records[2]["title"] = "password: hunter2hunter2"
    _start(_filing(repo, records), capsys)
    record = _wait(armed)
    assert record["jev"]["withheld"] == [3]
    assert [n for r in fake.requests for n in _asked(r)] == [1, 2, 4, 5]
    assert "hunter2hunter2" not in json.dumps(fake.requests)


@pytest.mark.parametrize(
    "body, part",
    [
        # past the cut of the index line, but listed bare among its names
        ("x " * 300 + "password: `hunter2hunter2`", "hunter2hunter2"),
        # cut at character 500, so the line holds too little to be recognised
        ("w" * 489 + " ghp_" + "Zq9" * 10, "ghp_Zq9"),
    ],
)
def test_a_secret_the_index_line_hides_holds_the_issue_back(
    repo, armed, fake, capsys, body, part
):
    records = [_record(n) for n in range(1, 6)]
    records[2]["body"] = body
    line = jev.entry_text(records[2])
    assert part in line and not jev.kinds_found(line)  # the line alone would be sent
    _start(_filing(repo, records), capsys)
    record = _wait(armed)
    assert record["jev"]["withheld"] == [3]
    assert [n for r in fake.requests for n in _asked(r)] == [1, 2, 4, 5]
    assert part not in json.dumps(fake.requests)


@pytest.mark.parametrize(
    "records, withheld",
    [([], []), ([_record(1, body="password: hunter2hunter2")], [1])],
)
def test_a_filing_with_nothing_to_send_is_not_a_usable_run(
    repo, armed, fake, capsys, records, withheld
):
    draft = _checked(_draft(repo, records, "Add a button."), [], [])
    line = _start(draft, capsys)
    assert line == "filing 1 of 20, 1 not run; this one not run: nothing_to_send"
    record = _wait(armed)
    _every_field(record)
    got = record["jev"]
    assert (got["status"], got["reason"]) == ("not_run", "nothing_to_send")
    assert (got["requests_planned"], got["requests_sent"]) == (0, 0)
    assert got["withheld"] == withheld and fake.requests == []


def test_a_secret_in_the_description_sends_nothing(repo, armed, fake, capsys):
    text = "Use password: hunter2hunter2 to log in."
    line = _start(_filing(repo, description=text), capsys)
    assert line.endswith("; this one not run: secret_in_description")
    record = _wait(armed, text)
    _every_field(record)
    assert record["jev"]["requests_sent"] == 0 and fake.requests == []


@pytest.mark.parametrize(
    "constant", ["FILING_TOKENS", "REQUEST_TOKENS", "QUESTION_TOKENS"]
)
def test_an_oversize_later_request_sends_nothing(
    repo, armed, fake, capsys, monkeypatch, constant
):
    records = [_record(n) for n in range(1, 34)]
    records[32]["title"] = "w " * 8_000  # only the second request is large
    bodies, _ = jev.build_requests(
        "Add a button.", [(r["number"], jev.entry_text(r)) for r in records]
    )
    assert jev.over_limit(bodies) is False  # so only the lowered limit can trip
    first = json.loads(bodies[0])
    limit = {
        "FILING_TOKENS": sum(jev.estimate(len(b)) for b in bodies) - 1,
        "REQUEST_TOKENS": jev.estimate(len(bodies[0])),
        "QUESTION_TOKENS": jev.estimate(len(jev._dumps(first["state"])) + 1000),
    }[constant]
    monkeypatch.setattr(jev, constant, limit)
    line = _start(_filing(repo, records), capsys)
    assert line.endswith("; this one not run: over_token_limit")
    record = _wait(armed)
    _every_field(record)
    assert record["jev"]["requests_planned"] == 2 and fake.requests == []


def test_an_error_after_the_record_leaves_it_not_run(repo, armed, fake, capsys):
    draft = _filing(repo)
    (draft / "shortlist.json").write_text("not json")
    line = _start(draft, capsys)  # it took a place, so it is never "skipped"
    assert line == "filing 1 of 20, 1 not run; this one not run: error_JSONDecodeError"
    record = _wait(armed)
    _every_field(record)
    assert record["jev"]["reason"] == "error_JSONDecodeError"
    assert set(record["today"].values()) == {"unavailable"}
    _unknown(record, "requests_planned", "estimated_tokens", "list", "withheld")
    assert record["jev"]["requests_sent"] == 0 and fake.requests == []


def test_an_error_after_the_requests_went_out_still_prints_the_place(
    repo, armed, fake, capsys, monkeypatch
):
    real = jev._fill_and_send

    def fail(_store):
        raise ValueError("text of a stored file")

    def send_then_break(*args):
        reason = real(*args)
        monkeypatch.setattr(jev, "read_records", fail)  # the count breaks
        return reason

    monkeypatch.setattr(jev, "_fill_and_send", send_then_break)
    line = _start(_filing(repo), capsys)
    assert line == "filing 1 of 20; count unavailable: error_ValueError"
    assert _wait(armed)["jev"]["status"] == "ok" and len(fake.requests) == 1


def test_any_error_before_a_record_still_exits_zero(repo, capsys, monkeypatch):
    monkeypatch.setattr(jev, "store_dir", lambda: 1 / 0)
    assert _start(_filing(repo), capsys) == "skipped"


def test_another_repository_or_a_foreign_url_leaves_no_record(
    repo, armed, fake, capsys
):
    foreign = _record(2, url="https://github.com/Somebody/Else/issues/2")
    assert _start(_filing(repo, [_record(1), foreign]), capsys) == "skipped"
    _git(repo, "remote", "set-url", "origin", "https://github.com/Somebody/Else.git")
    assert _start(_filing(repo, name="other"), capsys) == "skipped"
    assert _records_of(armed) == [] and fake.requests == []


def test_one_description_counts_once_and_a_twenty_first_is_full(
    repo, armed, fake, capsys
):
    draft = _filing(repo)
    _start(draft, capsys)
    _wait(armed)
    assert _start(draft, capsys) == "already counted"
    for position in range(2, 21):
        _fill(armed, position)
    other = _filing(repo, description="Something else.", name="other")
    assert _start(other, capsys) == f"full; report: {armed / 'comparison.md'}"
    assert len(_records_of(armed)) == 20 and len(fake.requests) == 1


def test_a_twentieth_filing_that_sends_nothing_still_reports(
    repo, armed, capsys, monkeypatch
):
    monkeypatch.delenv("JEV_API_KEY", raising=False)
    for position in range(1, 20):
        _fill(armed, position)
    report = armed / "comparison.md"
    line = _start(_filing(repo), capsys)
    assert line == (
        f"filing 20 of 20, 20 not run; this one not run: no_key; report: {report}"
    )
    assert report.is_file()
    report.unlink()
    other = _filing(repo, description="Something else.", name="other")
    assert _start(other, capsys) == f"full; report: {report}"
    assert report.is_file()


def _snapshot(folder):
    return {p.name: p.read_bytes() for p in folder.iterdir()}


@pytest.mark.parametrize("outcome", ["off", "agreeing", "failing", "disagreeing"])
def test_the_draft_folder_is_never_written(repo, armed, fake, capsys, outcome):
    if outcome == "off":
        (armed / "config.json").unlink()
    if outcome == "failing":
        fake.answer = lambda _n, _request: (500, b"", {})
    score = 0.0 if outcome == "disagreeing" else 0.9
    if outcome != "failing":
        fake.answer = lambda _n, request: _good(request, score=score)
    draft = _filing(repo)
    before = _snapshot(draft)
    _start(draft, capsys)
    if outcome != "off":
        _wait(armed)
    assert _snapshot(draft) == before


@pytest.mark.parametrize("status", [200, 500])
def test_the_trial_folder_holds_no_issue_or_description_text(
    repo, armed, fake, capsys, status
):
    if status == 500:
        fake.answer = lambda _n, request: (500, json.dumps(request).encode(), {})
    record = _record(1, body="Body-mark words.")
    record["title"] = "Title-mark"
    text = "Description-mark words."
    _start(_filing(repo, [record], text), capsys)
    assert _wait(armed, text)["jev"]["status"] == ("ok" if status == 200 else "not_run")
    stored = b"".join(p.read_bytes() for p in armed.rglob("*") if p.is_file())
    for mark in (b"Title-mark", b"Body-mark", b"Description-mark", b"#1 [OPEN]"):
        assert mark not in stored, mark


def test_start_returns_while_the_service_holds_its_reply(repo, armed, fake):
    fake.release = threading.Event()
    draft = _filing(repo)
    ran = subprocess.run(  # would hang here if the sender kept these pipes
        [sys.executable, str(SCRIPT), "start", "--draft", str(draft)],
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert (ran.returncode, ran.stdout) == (0, "filing 1 of 20, 0 not run\n")
    path = jev.record_path(armed, jev.filing_id("Add a button."))
    assert jev.read_record(path)["jev"]["status"] == "started"
    fake.release.set()
    assert _wait(armed)["jev"]["status"] == "ok"


def test_the_sender_has_its_own_session_and_no_output(
    repo, armed, fake, capsys, monkeypatch
):
    started = []
    real = subprocess.Popen

    def spy(*args, **kwargs):
        started.append((args[0], kwargs))
        return real(*args, **kwargs)

    monkeypatch.setattr(jev.subprocess, "Popen", spy)
    _start(_filing(repo), capsys)
    _wait(armed)
    command, options = next(s for s in started if s[0][-1] == "send")
    assert options["start_new_session"] is True
    assert options["stdout"] == options["stderr"] == subprocess.DEVNULL
    assert KEY not in " ".join(command)


# --- the switch-on ----------------------------------------------------------------


def _many(repo, count=33, name="arm"):
    return _draft(repo, [_record(n) for n in range(1, count + 1)], name=name)


def _arm(capsys, draft=None):
    capsys.readouterr()
    code = jev.main(["arm", *(["--draft", str(draft)] if draft else [])])
    return code, capsys.readouterr().out.strip()


def _answered(store):
    for _ in range(500):
        check = json.loads((store / "check.json").read_text())
        if check["status"] != "pending":
            return check
        time.sleep(0.02)
    pytest.fail("the check was never answered")


def test_an_empty_draft_value_is_a_refused_first_call(repo, capsys, monkeypatch):
    store = jev.store_dir()
    store.mkdir(parents=True)
    jev.write_json(store / "check.json", {"status": "passed", "started": time.time()})
    monkeypatch.setattr(jev, "launch", lambda job: pytest.fail("sent"))
    before = _snapshot(store)
    for value in ("", "  "):
        capsys.readouterr()
        assert jev.main(["arm", "--draft", value]) == 1
        assert capsys.readouterr().out == "refused: no_draft\n"
    assert _snapshot(store) == before  # the passed check switched nothing on


@pytest.mark.parametrize(
    ("break_it", "reason"),
    [
        ("config", "already_set_up"),
        ("check", "already_set_up"),
        ("record", "already_set_up"),
        ("url", "no_key"),
        ("key", "no_key"),
        ("main", "no_main_checkout"),
        ("foreign", "wrong_repository"),
        ("limit", "over_token_limit"),
        ("few", "too_few_issues"),
    ],
)
def test_the_first_arm_refuses_and_sends_nothing(
    repo, fake, capsys, monkeypatch, break_it, reason
):
    store = jev.store_dir()
    draft = _many(repo, count=31 if break_it == "few" else 33)
    if break_it in ("config", "check"):
        store.mkdir(parents=True)
        (store / f"{break_it}.json").write_text("{}")
    elif break_it == "record":
        jev.create_record(store, "a" * 16)
    elif break_it in ("url", "key"):
        monkeypatch.delenv(f"JEV_API_{break_it.upper()}")
    elif break_it == "main":
        monkeypatch.setattr(jev, "store_dir", lambda: None)
    elif break_it == "foreign":
        _git(repo, "remote", "set-url", "origin", "https://github.com/a/b.git")
    elif break_it == "limit":
        monkeypatch.setattr(jev, "REQUEST_TOKENS", 1)
    monkeypatch.setattr(jev, "launch", lambda job: pytest.fail("sent"))
    assert _arm(capsys, draft) == (1, f"refused: {reason}")
    assert fake.requests == []
    if break_it != "check":
        assert not (store / "check.json").exists()


def test_the_first_arm_returns_while_the_service_holds_its_reply(repo, fake):
    fake.release = threading.Event()
    ran = subprocess.run(  # would hang here if the sender kept these pipes
        [sys.executable, str(SCRIPT), "arm", "--draft", str(_many(repo))],
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert (ran.returncode, ran.stdout) == (0, "check started\n")
    store = jev.store_dir()
    assert not (store / "config.json").exists()
    fake.release.set()
    assert _answered(store)["status"] == "passed"
    assert not (store / "config.json").exists()


def test_a_passed_check_switches_the_trial_on_and_takes_no_place(repo, fake, capsys):
    fake.release = threading.Event()
    assert _arm(capsys, _many(repo)) == (0, "check started")
    assert _arm(capsys) == (0, "check still running")
    fake.release.set()
    store = jev.store_dir()
    _answered(store)
    assert _arm(capsys) == (0, "trial on")
    config = json.loads((store / "config.json").read_text())
    assert (config["model"], config["limit"], config["target"]) == (
        jev.MODEL,
        0.23,
        20,
    )
    assert config["armed"] > 0 and config["readings"] == list(jev.READINGS)
    assert not (store / "records").exists()
    assert len(fake.requests) == 1
    assert len(fake.requests[0]["questions"]) == 128
    assert _arm(capsys) == (0, "trial on")


def test_a_second_switch_on_while_paused_is_refused(repo, fake, capsys):
    store = jev.store_dir()
    _arm(capsys, _many(repo))
    _answered(store)
    assert _arm(capsys) == (0, "trial on")
    settings, paused = store / "config.json", store / "config.json.paused"
    before = settings.read_bytes()
    settings.rename(paused)  # how the trial is paused
    assert _arm(capsys) == (1, "refused: trial_paused")
    assert not settings.exists() and paused.read_bytes() == before
    paused.rename(settings)
    assert _arm(capsys) == (0, "trial on")
    assert settings.read_bytes() == before


def test_a_switch_on_cut_short_is_refused_afterwards(repo, fake, capsys, monkeypatch):
    store = jev.store_dir()
    _arm(capsys, _many(repo))
    _answered(store)
    real, written = jev.write_json, []

    def dies(path, data):  # the process stops between the two writes
        written.append(path.name)
        if len(written) == 2:
            raise OSError("killed")
        real(path, data)

    monkeypatch.setattr(jev, "write_json", dies)
    assert _arm(capsys) == (1, "refused: error_OSError")
    monkeypatch.setattr(jev, "write_json", real)
    assert written == ["check.json", "config.json"]  # the mark leads
    assert _arm(capsys) == (1, "refused: trial_paused")
    assert not (store / "config.json").exists()


@pytest.mark.parametrize("sign", ["settings moved aside", "a record", "the report"])
def test_a_check_the_previous_version_left_passed_is_refused(repo, fake, capsys, sign):
    store = jev.store_dir()
    _arm(capsys, _many(repo))
    check = _answered(store)
    assert _arm(capsys) == (0, "trial on")
    check["status"] = "passed"  # what the previous version left behind
    jev.write_json(store / "check.json", check)
    settings = store / "config.json"
    if sign == "a record":
        assert jev.create_record(store, "f" * 16)[0] == "counted"
        settings.rename(store / "off.json")
    elif sign == "the report":  # the only sign left: no settings name, no record
        (store / jev.REPORT_NAME).write_text("# report\n")
        settings.rename(store / "off.json")
    else:
        settings.rename(store / "config.json.paused")
    assert _arm(capsys) == (1, "refused: trial_paused")
    assert not settings.exists()
    assert json.loads((store / "check.json").read_text())["status"] == "used"


def test_a_secret_beyond_the_index_line_keeps_that_issue_out(repo, fake, capsys):
    records = [_record(n) for n in range(1, 41)]
    hidden = "x " * 300 + "\n```\npassword: hunter2hunter2\n```\n"
    records[39]["body"] = hidden  # the newest issue, after character 500
    assert not jev.kinds_found(jev.entry_text(records[39]))
    _arm(capsys, _draft(repo, records, name="arm"))
    assert _answered(jev.store_dir())["own_number"] == 39
    assert _asked(fake.requests[0]) == list(range(8, 40))
    assert fake.requests[0]["state"] == {"new_issue": "Title 39\n\nPlain body."}
    assert "hunter2hunter2" not in json.dumps(fake.requests)


def _ranked(higher):
    """The posed issue (#33) scores 0.5 on shared_work; ``higher`` others beat it."""

    def reply(_n, request):
        status, body, headers = _good(request)
        data = json.loads(body)
        data["answers"]["i33_shared_work"]["noul"] = 0.5
        for number in range(2, 2 + higher):
            data["answers"][f"i{number}_shared_work"]["noul"] = 0.9
        data["answers"]["i20_same_code"]["noul"] = 1.0  # only shared_work ranks
        return status, json.dumps(data).encode(), headers

    return reply


def test_the_posed_issue_may_rank_third(repo, fake, capsys):
    fake.answer = _ranked(2)
    _arm(capsys, _many(repo))
    assert _answered(jev.store_dir())["status"] == "passed"
    assert _arm(capsys) == (0, "trial on")


def _without(change):
    def reply(_n, request):
        status, body, headers = _good(request)
        data = json.loads(body)
        change(data)
        return status, json.dumps(data).encode(), headers

    return reply


@pytest.mark.parametrize(
    ("answer", "reason"),
    [
        (_ranked(3), "wrong_ranking"),
        (_without(lambda d: d["answers"].pop("i2_same_code")), "bad_reply"),
        (_without(lambda d: d.update(model="jev-2")), "bad_reply"),
        (_without(lambda d: d["usage"].pop("output_tokens")), "bad_reply"),
        (lambda _n, _request: (500, b"", {}), "http_500"),
    ],
)
def test_a_failed_check_writes_no_settings_and_is_not_rerun(
    repo, fake, capsys, answer, reason
):
    fake.answer = answer
    draft = _many(repo)
    _arm(capsys, draft)
    store = jev.store_dir()
    _answered(store)
    assert _arm(capsys) == (1, f"check failed: {reason}")
    assert _arm(capsys) == (1, f"check failed: {reason}")
    assert _arm(capsys, draft) == (1, "refused: already_set_up")
    assert not (store / "config.json").exists() and len(fake.requests) == 1


def test_an_old_pending_check_fails_as_unfinished(repo, capsys):
    store = jev.store_dir()
    assert _arm(capsys) == (1, "check failed: no_check")
    store.mkdir(parents=True)
    old = time.time() - jev.STALE_SECONDS - 1
    jev.write_json(store / "check.json", {"status": "pending", "started": old})
    assert _arm(capsys) == (1, "check failed: did_not_finish")
    assert not (store / "config.json").exists()


# --- the create instructions ------------------------------------------------------

CREATE = ROOT / "src/superclaude/skills/sc-issue-protocol/refs/create.md"


def test_the_trial_step_sits_between_the_judging_and_the_precedent_wave():
    sections = re.split(r"(?m)^(?=## )", CREATE.read_text(encoding="utf-8"))
    titles = [section.splitlines()[0] for section in sections]
    at = titles.index("## Jev trial: recorded only (orchestrator)")
    assert titles[at - 1].startswith("## Wave 1b:")
    assert "merge_related_issues.py" in sections[at - 1]
    assert titles[at + 1].startswith("## Wave 1c:")
    paragraph = sections[at].split("\n\n", 1)[1].strip()
    assert "\n" not in paragraph
    for words in (
        "After the Wave 1b merge succeeds",  # the counting rule's comment relies on it
        'uv run --no-project python "<skill base>/scripts/jev_trial.py" '
        "start --draft <D>` as its own Bash call, never chained to another command",
        "whatever it prints or returns, go on",
        "Never open the trial folder",
        "Repeat its one line in the final output",
    ):
        assert words in paragraph, words
    assert CREATE.read_text(encoding="utf-8").count("jev_trial.py") == 1


def test_the_removal_note_names_every_file_that_mentions_the_trial():
    note = jev.__doc__.split("To remove the trial:")[1]
    for name in (
        "its test",
        "refs/create.md",
        "SKILL.md",
        "test_decide_pipeline_suite.py",
    ):
        assert name in note, name


def test_without_a_file_lock_no_command_records_or_sends(
    repo, fake, capsys, monkeypatch
):
    monkeypatch.setattr(jev, "fcntl", None)
    monkeypatch.setattr(jev, "launch", lambda job: pytest.fail("sent"))
    assert _arm(capsys, _many(repo)) == (1, "refused: locked")
    store = jev.store_dir()
    store.mkdir(parents=True)
    jev.write_json(store / "config.json", {})
    assert _start(_filing(repo), capsys) == "skipped"
    assert not (store / "records").exists() and fake.requests == []


def test_a_failing_report_command_prints_only_the_error_class(capsys, monkeypatch):
    def fail(_store):
        raise ValueError("text of a stored file")

    monkeypatch.setattr(jev, "maybe_report", fail)
    assert jev.main(["report"]) == 1
    assert capsys.readouterr() == ("report failed: error_ValueError\n", "")


def test_the_retest_limits_are_the_ones_the_report_shows():
    text = jev.READINGS[2]
    assert all(f"{limit:.2f}" in text for limit in jev.RETEST_LIMITS)
