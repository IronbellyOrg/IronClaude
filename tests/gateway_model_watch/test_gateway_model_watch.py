"""Tests for scripts/gateway_model_watch.py: invented names, no real gateway."""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "gateway_model_watch.py"

_spec = importlib.util.spec_from_file_location("gateway_model_watch", SCRIPT)
mod = importlib.util.module_from_spec(_spec)
sys.modules["gateway_model_watch"] = mod
_spec.loader.exec_module(mod)

KEY = "placeholder-not-a-secret"


def listing(*names, **extra):
    return json.dumps({"data": [{"id": name} for name in names], **extra}).encode()


@pytest.fixture
def gateway():
    """A local fake gateway. Set .status, .body and .location; read .seen."""

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            server.seen.append((self.path, self.headers.get("Authorization")))
            self.send_response(server.status)
            if server.location:
                self.send_header("Location", server.location)
            self.end_headers()
            self.wfile.write(server.body)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.status, server.body, server.location = 200, listing("alpha-1"), None
    server.seen = []
    server.url = f"http://127.0.0.1:{server.server_address[1]}"
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield server
    server.shutdown()
    server.server_close()


def env(url, key=KEY):
    return {mod.URL_VAR: url, mod.KEY_VAR: key}


# --- Task 1: reading the list and the catalog files ---


@pytest.mark.parametrize(
    "body",
    [
        b"not json",
        b"[]",
        b"{}",
        b'{"data": []}',
        b'{"data": {}}',
        b'{"data": [{}]}',
        b'{"data": [{"id": 3}]}',
        b'{"data": ["alpha-1"]}',
        listing("alpha-1", "claude-gw-beta"),
        listing("alpha-1", "claude-gw-tier1a[1m]"),
        listing("alpha-1[1m]"),
    ],
)
def test_bad_list_is_failed_never_empty(body):
    assert mod.parse_listing(body) == ("failed", set())


def test_has_more_is_incomplete():
    assert mod.parse_listing(listing("alpha-1", has_more=True)) == ("incomplete", set())


def test_context_marker_entries_are_dropped():
    body = listing("claude-opus-5-6", "claude-opus-5-6[1m]")
    assert mod.parse_listing(body) == ("ok", {"claude-opus-5-6"})


def test_unreadable_saved_reply_is_failed(tmp_path):
    assert mod.read_listing(tmp_path / "absent.json") == ("failed", set())


def test_one_request_with_key_and_time_limit(gateway, monkeypatch):
    limits = []
    real_open = mod.OPENER.open

    def spy(request, timeout):
        limits.append(timeout)
        return real_open(request, timeout=timeout)

    monkeypatch.setattr(mod.OPENER, "open", spy)
    result = mod.read_listing(environ=env(gateway.url + "/"))
    assert result == ("ok", {"alpha-1"})
    assert gateway.seen == [("/v1/models", f"Bearer {KEY}")]
    assert limits == [30]


def test_proxy_variables_are_ignored(gateway, monkeypatch):
    monkeypatch.setenv("http_proxy", "http://127.0.0.1:1")
    monkeypatch.delenv("no_proxy", raising=False)
    assert mod.read_listing(environ=env(gateway.url))[0] == "ok"


@pytest.mark.parametrize("status", [204, 302, 404, 500])
def test_non_200_and_redirects_are_failed_without_a_second_request(gateway, status):
    gateway.status = status
    gateway.location = gateway.url + "/elsewhere"
    assert mod.read_listing(environ=env(gateway.url)) == ("failed", set())
    assert len(gateway.seen) == 1


def test_request_error_is_failed():
    assert mod.read_listing(environ=env("http://127.0.0.1:1")) == ("failed", set())


def test_only_the_monitor_settings_count(gateway):
    other = {"LITELLM_BASE_URL": gateway.url, "LITELLM_API_KEY": KEY}
    with pytest.raises(mod.SettingError):
        mod.read_listing(environ=other)
    assert gateway.seen == []


@pytest.mark.parametrize(
    ("url", "key"),
    [
        ("secret-host.invalid:4000", KEY),
        ("ftp://secret-host.invalid", KEY),
        ("http://", KEY),
        ("http://[", KEY),
        ("http://secret-host.invalid?q=1", KEY),
        ("http://secret-host.invalid", KEY + "\n"),
        ("http://secret-host.invalid", "two words"),
        ("http://secret-host.invalid", ""),
        ("http://secret-host.invalid:notaport", KEY),
        ("http://secret-host.invalid:70000", KEY),
    ],
)
def test_bad_setting_message_holds_no_value(url, key, capsys):
    with pytest.raises(mod.SettingError) as caught:
        mod.read_listing(environ=env(url, key))
    shown = str(caught.value) + "".join(capsys.readouterr())
    assert "secret-host" not in shown and KEY not in shown


def test_failing_request_prints_nothing(gateway, capsys):
    gateway.status, gateway.body = 500, b"reply-text-marker"
    mod.read_listing(environ=env(gateway.url))
    assert capsys.readouterr() == ("", "")


def test_certificate_checks_stay_on():
    source = SCRIPT.read_text()
    assert "ssl" not in source and "context=" not in source


@pytest.mark.parametrize(
    ("catalogs", "name", "kind"),
    [
        ([{"alpha-1": {"mode": "chat"}}], "alpha-1", "chat"),
        ([{"alpha-1": {"mode": "responses"}}], "alpha-1", "chat"),
        ([{"alpha-1": {"mode": "image_generation"}}], "alpha-1", "not_chat"),
        ([{"alpha-1": {}}], "alpha-1", "unknown"),
        ([{"alpha-1": {"mode": None}}], "alpha-1", "unknown"),
        ([], "alpha-1", "unknown"),
        ([{"xai/grok-4.7": {"mode": "chat"}}], "grok-4.7", "chat"),
        ([{"a/x": {"mode": "chat"}, "b/c/x": {"mode": "embedding"}}], "x", "unknown"),
        (
            [{"a/x": {"mode": "embedding"}, "b/x": {"mode": "embedding"}}],
            "x",
            "not_chat",
        ),
        ([{"a/x": {"mode": "chat"}, "b/x": {}}], "x", "unknown"),
        ([{"x": {"mode": "embedding"}, "a/x": {"mode": "chat"}}], "x", "not_chat"),
        ([{"x": {"mode": "chat"}}, {"x": {"mode": "embedding"}}], "x", "not_chat"),
        ([{"x": {"mode": "embedding"}}, {"x": {"mode": "chat"}}], "x", "chat"),
        ([{"x": {"mode": "chat"}}, {"x": {}}], "x", "chat"),
        (
            [{"Alpha-1": {"mode": "chat"}, "p/ALPHA-1": {"mode": "chat"}}],
            "alpha-1",
            "unknown",
        ),
        (
            [{"meta/muse-wonder-1.0": {"mode": "chat"}}],
            "muse-wonder-full-1.0",
            "unknown",
        ),
        (
            [{"prefix-x": {"mode": "chat"}, "p/prefix-x": {"mode": "chat"}}],
            "x",
            "unknown",
        ),
    ],
)
def test_kind_from_catalog_entries(catalogs, name, kind):
    assert mod.kind_of(name, catalogs) == kind


@pytest.mark.parametrize(
    "content", [None, "not json", "[1]", '{"alpha-1": "image_generation"}']
)
def test_one_unreadable_catalog_makes_all_unreadable(tmp_path, content):
    good = tmp_path / "good.json"
    good.write_text('{"alpha-1": {"mode": "chat"}}')
    bad = tmp_path / "bad.json"
    if content is not None:
        bad.write_text(content)
    assert mod.load_catalogs([good]) == [{"alpha-1": {"mode": "chat"}}]
    assert mod.load_catalogs([good, bad]) is None


# --- Task 2: the private state ---

REFERENCE = {
    "observed_at": "2026-12-01T10:00:00Z",
    "purpose": "invented test list",
    "ids": ["alpha-1", "beta-unused-1"],
    "history": ["gamma-removed-1"],
}


def write_json(path, payload):
    path.write_text(json.dumps(payload))
    return path


def make_state(tmp_path, access="team-a", reference=REFERENCE):
    state = tmp_path / "state.json"
    args = ["init", "--state", str(state)]
    args += ["--reference", str(write_json(tmp_path / "reference.json", reference))]
    if access is not None:
        args += ["--access", access]
    assert mod.main(args) == 0
    return state


def test_init_records_every_reference_name_as_known(tmp_path):
    state = make_state(tmp_path)
    assert json.loads(state.read_text()) == {
        "schema": 1,
        "reference_observed_at": "2026-12-01T10:00:00Z",
        "access": "team-a",
        "proposed_access": None,
        "known": ["alpha-1", "beta-unused-1", "gamma-removed-1"],
        "pending": {},
        "delivered": [],
        "held": {},
    }
    assert state.stat().st_mode & 0o777 == 0o600
    assert not list(tmp_path.glob(".model-watch-*"))


def test_init_without_a_label_stores_none(tmp_path):
    state = make_state(tmp_path, access=None)
    assert json.loads(state.read_text())["access"] is None


def run_init(tmp_path, reference, *extra):
    state = tmp_path / "state.json"
    path = write_json(tmp_path / "reference.json", reference)
    args = ["init", "--state", str(state), "--reference", str(path), *extra]
    return mod.main(args), state


@pytest.mark.parametrize(
    "change",
    [
        {"ids": []},
        {"ids": None},
        {"ids": {"alpha-1": True}},
        {"ids": ["alpha-1", ""]},
        {"ids": ["alpha-1", 3]},
        {"history": {"removed": ["gamma-removed-1"]}},
        {"history": None},
        {"observed_at": None},
        {"observed_at": "2026-12-01"},
        {"observed_at": "2026-12-01T10:00:00"},
        {"observed_at": "yesterday"},
    ],
)
def test_init_refuses_a_bad_reference(tmp_path, change):
    code, state = run_init(tmp_path, {**REFERENCE, **change})
    assert code == 2 and not state.exists()


def test_init_accepts_a_numeric_offset_and_no_history(tmp_path):
    reference = {"observed_at": "2026-12-01T10:00:00-06:00", "ids": ["alpha-1"]}
    assert run_init(tmp_path, reference)[0] == 0


@pytest.mark.parametrize("label", ["", "   "])
def test_init_refuses_a_blank_label(tmp_path, label):
    code, state = run_init(tmp_path, REFERENCE, "--access", label)
    assert code == 2 and not state.exists()


def test_init_refuses_a_missing_reference_and_an_existing_state(tmp_path):
    state = tmp_path / "state.json"
    args = ["init", "--state", str(state), "--reference", str(tmp_path / "absent")]
    assert mod.main(args) == 2 and not state.exists()
    make_state(tmp_path)
    before = state.read_bytes()
    assert run_init(tmp_path, {**REFERENCE, "ids": ["other-1"]})[0] == 2
    assert state.read_bytes() == before


@pytest.mark.parametrize(
    "content",
    [None, "not json", "[]", "{}", '{"schema": 2}'],
)
def test_a_missing_or_damaged_state_is_refused_and_not_rebuilt(tmp_path, content):
    state = tmp_path / "state.json"
    if content is not None:
        state.write_text(content)
    with pytest.raises(mod.SettingError):
        mod.load_state(str(state))
    assert (state.read_text() if state.exists() else None) == content


def test_a_linked_state_path_resolves_to_one_lock_and_file(tmp_path):
    state = make_state(tmp_path)
    link = tmp_path / "link.json"
    link.symlink_to(state)
    with mod.locked(str(link)) as path:
        assert path == str(state)


def test_a_writing_command_waits_for_the_lock(tmp_path):
    state = tmp_path / "state.json"
    reference = write_json(tmp_path / "reference.json", REFERENCE)
    command = [sys.executable, str(SCRIPT), "init", "--state", str(state)]
    command += ["--reference", str(reference)]
    with mod.locked(str(state)):
        process = subprocess.Popen(command)
        with pytest.raises(subprocess.TimeoutExpired):
            process.wait(timeout=1)
        assert not state.exists()
    assert process.wait(timeout=20) == 0
    assert state.exists()


def test_usage_errors_do_not_repeat_the_values(capsys):
    for argv in (["init", "--secret-model-name"], ["secret-model-name"]):
        with pytest.raises(SystemExit) as caught:
            mod.main(argv)
        assert caught.value.code == 2
    shown = "".join(capsys.readouterr())
    assert "secret-model-name" not in shown and "usage:" in shown


def test_unexpected_errors_print_the_type_only(monkeypatch, tmp_path, capsys):
    def broken(*args):
        raise RuntimeError("secret-model-name")

    monkeypatch.setattr(mod, "init", broken)
    args = ["init", "--state", "s", "--reference", "r"]
    assert mod.main(args) == 2
    assert capsys.readouterr().err == "error: unexpected RuntimeError\n"


@pytest.mark.parametrize("field", sorted(mod.STATE_FIELDS))
def test_a_state_lacking_any_field_is_refused(tmp_path, field):
    state = make_state(tmp_path)
    payload = json.loads(state.read_text())
    del payload[field]
    write_json(state, payload)
    with pytest.raises(mod.SettingError):
        mod.load_state(str(state))


def test_a_state_with_a_wrong_held_reason_is_refused(tmp_path):
    state = make_state(tmp_path)
    payload = json.loads(state.read_text())
    for reason in ("other", ["kind_unknown"]):
        write_json(state, {**payload, "held": {"alpha-2": reason}})
        with pytest.raises(mod.SettingError):
            mod.load_state(str(state))
    write_json(state, payload)
    assert mod.load_state(str(state)) == payload


# --- Task 3: the check ---

CHAT = {"mode": "chat"}
CATALOG = {
    "alpha-1": CHAT,
    "alpha-2": CHAT,
    "alpha-3": CHAT,
    "draw-1": {"mode": "image_generation"},
    "alpha-2-contributor": CHAT,
    "bad name": CHAT,
}


class Monitor:
    """One state, run through the command line with saved replies."""

    def __init__(self, tmp_path, capsys, access="team-a"):
        self.path = tmp_path
        self.capsys = capsys
        self.state = make_state(tmp_path, access=access)
        self.out = tmp_path / "out.json"
        self.catalog = write_json(tmp_path / "catalog.json", CATALOG)

    def check(self, *names, access="team-a", catalog=True, extra=(), **reply):
        listed = self.path / "listing.json"
        listed.write_bytes(listing(*names, **reply))
        args = ["check", "--state", str(self.state), "--access", access]
        args += ["--out", str(self.out), "--listing", str(listed)]
        if catalog:
            args += ["--catalog", str(self.catalog)]
        self.code = mod.main([*args, *extra])
        self.stdout, self.stderr = self.capsys.readouterr()
        if not self.out.exists():
            return None
        return json.loads(self.out.read_text())

    def stored(self):
        return json.loads(self.state.read_text())


@pytest.fixture
def monitor(tmp_path, capsys):
    return Monitor(tmp_path, capsys)


def ids(output, key="candidates"):
    return [entry["upstream_id"] for entry in output[key]]


def reasons(output):
    return {entry["upstream_id"]: entry["reason"] for entry in output["held"]}


KNOWN = ("alpha-1", "beta-unused-1", "gamma-removed-1")


def test_first_check_reports_only_new_chat_models(monitor):
    output = monitor.check(*KNOWN, "alpha-2")
    assert monitor.code == 0 and ids(output) == ["alpha-2"]
    assert output["candidates"][0]["candidate_id"] == "gateway-model:alpha-2"
    assert set(output) == {
        "schema",
        "checked_at",
        "result",
        "candidates",
        "held",
        "parent",
    }
    assert output["schema"] == "gateway-model-candidates/1"
    assert monitor.out.stat().st_mode & 0o777 == 0o600
    assert monitor.stdout == (
        "result=ok\ncandidates=1\nundelivered=1\nheld=0\nnewly_held=0\ncatalog=ok\n"
    )
    assert monitor.stderr == ""
    assert not list(monitor.path.glob(".model-watch-*"))


def test_repeat_and_reordered_reads_change_nothing(monitor):
    first = monitor.check(*KNOWN, "alpha-2")
    before = monitor.state.read_bytes(), monitor.state.stat().st_mtime_ns
    for names in (("alpha-1", "alpha-2"), ("alpha-2", "alpha-1")):
        again = monitor.check(*names)
        assert again["candidates"] == first["candidates"]
        assert (monitor.state.read_bytes(), monitor.state.stat().st_mtime_ns) == before


def test_vanished_names_are_neither_reported_nor_forgotten(monitor):
    first = monitor.check(*KNOWN, "alpha-2")
    stale = monitor.check("alpha-1")
    assert stale["candidates"] == [] and stale["held"] == []
    assert "beta-unused-1" in monitor.stored()["known"]
    back = monitor.check(*KNOWN, "alpha-2")
    assert back["candidates"] == first["candidates"]


@pytest.mark.parametrize("stored", [None, "team-old"])
def test_unverified_access_holds_and_reports_nothing(tmp_path, capsys, stored):
    monitor = Monitor(tmp_path, capsys, access=stored)
    output = monitor.check("alpha-1", "alpha-2")
    assert output["candidates"] == []
    assert reasons(output) == {"alpha-2": "visibility_changed"}
    assert monitor.stored()["access"] == stored
    assert monitor.stored()["proposed_access"] == "team-a"
    assert monitor.stored()["pending"] == {}


def test_a_changed_label_also_hides_waiting_candidates(monitor):
    monitor.check("alpha-1", "alpha-2")
    changed = monitor.check("alpha-1", "alpha-2", "alpha-3", access="team-b")
    assert changed["candidates"] == []
    assert reasons(changed) == {"alpha-3": "visibility_changed"}
    assert monitor.stored()["proposed_access"] == "team-b"
    back = monitor.check("alpha-1", "alpha-2", "alpha-3")
    assert ids(back) == ["alpha-2"]
    assert reasons(back) == {"alpha-3": "visibility_changed"}
    assert monitor.stored()["proposed_access"] is None


def test_only_chat_names_can_reach_a_model_request(monitor):
    output = monitor.check(
        "alpha-1", "draw-1", "mystery-1", "alpha-2-contributor", "bad name", "x" * 129
    )
    assert output["candidates"] == []
    assert reasons(output) == {
        "draw-1": "not_chat",
        "mystery-1": "kind_unknown",
        "bad name": "unusual_name",
        "x" * 129: "unusual_name",
    }
    assert "alpha-2-contributor" in monitor.stored()["known"]


@pytest.mark.parametrize("state_of_catalog", ["none", "unreadable", "no entry"])
def test_without_evidence_a_name_waits_and_is_not_lost(monitor, state_of_catalog):
    if state_of_catalog == "no entry":
        write_json(monitor.catalog, {})
    if state_of_catalog == "unreadable":
        monitor.catalog.write_text("not json")
    output = monitor.check("alpha-1", "alpha-2", catalog=state_of_catalog != "none")
    assert monitor.code == 0 and reasons(output) == {"alpha-2": "kind_unknown"}
    shown = (
        "unreadable"
        if state_of_catalog == "unreadable"
        else ("none" if state_of_catalog == "none" else "ok")
    )
    assert monitor.stdout.endswith(f"catalog={shown}\n")
    write_json(monitor.catalog, CATALOG)
    assert ids(monitor.check("alpha-1", "alpha-2")) == ["alpha-2"]


def test_a_corrected_entry_releases_a_not_chat_hold(monitor):
    assert reasons(monitor.check("alpha-1", "draw-1")) == {"draw-1": "not_chat"}
    write_json(monitor.catalog, {"draw-1": CHAT})
    assert ids(monitor.check("alpha-1", "draw-1")) == ["draw-1"]


def test_held_lists_only_names_in_this_read(monitor):
    monitor.check("alpha-1", "mystery-1")
    assert monitor.check("alpha-1")["held"] == []
    assert monitor.stored()["held"] == {"mystery-1": "kind_unknown"}


@pytest.mark.parametrize(
    ("names", "reply", "result"),
    [
        (("alpha-9",), {}, "failed"),
        (("alpha-1", "claude-gw-beta"), {}, "failed"),
        (("alpha-1", "alpha-2"), {"has_more": True}, "incomplete"),
    ],
)
def test_a_bad_read_changes_nothing_and_replaces_the_output(
    monitor, names, reply, result
):
    monitor.check("alpha-1", "alpha-3")
    before = monitor.state.read_bytes()
    output = monitor.check(*names, **reply)
    assert monitor.code == 1 and monitor.state.read_bytes() == before
    assert (output["result"], output["candidates"], output["held"]) == (result, [], [])
    assert ids(monitor.check("alpha-1", "alpha-3", "alpha-2")) == ["alpha-2", "alpha-3"]


@pytest.mark.parametrize("damage", ["missing", "corrupt", "label", "settings"])
def test_a_refused_run_leaves_no_older_output(monitor, monkeypatch, damage):
    monitor.check("alpha-1", "alpha-2")
    assert monitor.out.exists()
    extra = ()
    access = "team-a"
    if damage == "missing":
        monitor.state.unlink()
    if damage == "corrupt":
        monitor.state.write_text("not json")
    if damage == "label":
        access = "  "
    if damage == "settings":
        monkeypatch.delenv(mod.URL_VAR, raising=False)
        args = ["check", "--state", str(monitor.state), "--access", access]
        assert mod.main([*args, "--out", str(monitor.out)]) == 2
        assert not monitor.out.exists()
        return
    assert monitor.check("alpha-1", "alpha-2", access=access, extra=extra) is None
    assert monitor.code == 2
    assert "alpha" not in monitor.stderr
    if damage == "missing":
        assert not monitor.state.exists()


@pytest.mark.parametrize(
    "target", ["state", "dotted", "link", "hardlink", "lock", "catalog", "listing"]
)
def test_out_may_not_name_the_state_or_an_input(monitor, monkeypatch, target):
    monitor.check("alpha-1", "alpha-2")
    monkeypatch.chdir(monitor.path)
    (monitor.path / "soft.json").symlink_to(monitor.state)
    os.link(monitor.state, monitor.path / "hard.json")
    out = {
        "state": str(monitor.state),
        "dotted": "./state.json",
        "link": "soft.json",
        "hardlink": "hard.json",
        "lock": "state.json.lock",
        "catalog": "catalog.json",
        "listing": "listing.json",
    }[target]
    kept = monitor.path / out
    before = kept.read_bytes()
    args = ["check", "--state", str(monitor.state), "--access", "team-a", "--out", out]
    args += ["--listing", str(monitor.path / "listing.json")]
    args += ["--catalog", str(monitor.catalog)]
    assert mod.main(args) == 2
    assert kept.read_bytes() == before


def test_a_live_run_makes_one_request_and_prints_no_name(
    gateway, tmp_path, capsys, monkeypatch
):
    state = make_state(tmp_path)
    monkeypatch.setenv(mod.URL_VAR, gateway.url)
    monkeypatch.setenv(mod.KEY_VAR, KEY)
    gateway.body = listing("alpha-1", "alpha-2")
    catalog = write_json(tmp_path / "catalog.json", CATALOG)
    out = tmp_path / "out.json"
    args = ["check", "--state", str(state), "--access", "team-a", "--out", str(out)]
    args += ["--catalog", str(catalog)]
    for _ in range(2):
        gateway.seen.clear()
        assert mod.main(args) == 0
        assert [path for path, _ in gateway.seen] == ["/v1/models"]
    shown = "".join(capsys.readouterr())
    assert "alpha" not in shown and KEY not in shown and gateway.url not in shown
    assert json.loads(out.read_text())["candidates"]


@pytest.mark.parametrize("url", ["http://:4000", "http://user@"])
def test_an_address_without_a_host_is_refused(url):
    with pytest.raises(mod.SettingError):
        mod.gateway_settings(env(url))


# --- Task 4: one named model ---


def test_a_named_run_judges_and_reports_that_name_only(monitor):
    monitor.check("alpha-1", "alpha-2")
    before = monitor.stored()["pending"]["alpha-2"]
    named = monitor.check(
        "alpha-1", "alpha-2", "alpha-3", "mystery-1", extra=("--id", "alpha-3")
    )
    assert monitor.code == 0 and ids(named) == ["alpha-3"] and named["held"] == []
    assert named["named"] == {"upstream_id": "alpha-3", "status": "candidate"}
    stored = monitor.stored()
    assert stored["held"] == {} and stored["pending"]["alpha-2"] == before


def test_an_empty_name_is_a_normal_run(monitor):
    output = monitor.check("alpha-1", "alpha-2", "mystery-1", extra=("--id", ""))
    assert ids(output) == ["alpha-2"] and ids(output, "held") == ["mystery-1"]
    assert "named" not in output


@pytest.mark.parametrize(
    ("name", "status"),
    [
        ("absent-1", "not_listed"),
        ("alpha-2", "candidate"),
        ("draw-1", "ineligible"),
        ("alpha-2-contributor", "ineligible"),
        ("mystery-1", "held"),
        ("alpha-1", "known"),
    ],
)
def test_named_status(monitor, name, status):
    listed = ("alpha-1", "alpha-2", "draw-1", "alpha-2-contributor", "mystery-1")
    output = monitor.check(*listed, extra=("--id", name))
    assert output["named"] == {"upstream_id": name, "status": status}


def test_a_waiting_name_under_another_label_is_held(monitor):
    monitor.check("alpha-1", "alpha-2")
    before = monitor.state.read_bytes()
    output = monitor.check(
        "alpha-1", "alpha-2", access="team-b", extra=("--id", "alpha-2")
    )
    assert output["candidates"] == [] and output["named"]["status"] == "held"
    assert monitor.state.read_bytes() == before


def test_a_named_run_under_another_label_proposes_nothing(monitor):
    output = monitor.check(
        "alpha-1", "alpha-3", access="team-b", extra=("--id", "alpha-3")
    )
    assert output["candidates"] == []
    assert reasons(output) == {"alpha-3": "visibility_changed"}
    stored = monitor.stored()
    assert stored["access"] == "team-a" and stored["proposed_access"] is None


def test_a_failed_named_run_says_nothing_about_the_name(monitor):
    output = monitor.check("absent-9", extra=("--id", "absent-9"))
    assert monitor.code == 1 and "named" not in output


# --- Task 5: settling names and labels ---


def command(monitor, *args):
    code = mod.main([args[0], "--state", str(monitor.state), *args[1:]])
    monitor.stdout, monitor.stderr = monitor.capsys.readouterr()
    return code


def snapshot(monitor):
    return monitor.state.read_bytes(), monitor.state.stat().st_mtime_ns


@pytest.mark.parametrize("name", ["alpha-2", "mystery-1"])
def test_mark_known_ends_reporting_and_repeats_quietly(monitor, name):
    monitor.check("alpha-1", "alpha-2", "mystery-1")
    assert command(monitor, "mark", "--id", name, "--as", "known") == 0
    before = snapshot(monitor)
    assert command(monitor, "mark", "--id", name, "--as", "known") == 0
    assert snapshot(monitor) == before
    output = monitor.check("alpha-1", "alpha-2", "mystery-1")
    assert name not in ids(output) + ids(output, "held")


def test_mark_new_still_needs_the_chat_check(monitor):
    listed = ("alpha-1", "bad name", "draw-1", "beta-contributor")
    monitor.check(*listed, access="team-b")
    for name in ("bad name", "draw-1", "beta-contributor"):
        assert command(monitor, "mark", "--id", name, "--as", "new") == 0
    output = monitor.check(*listed)
    assert ids(output) == ["bad name"]
    assert reasons(output) == {"draw-1": "not_chat"}
    assert "beta-contributor" in monitor.stored()["known"]


@pytest.mark.parametrize(
    "args",
    [
        ("mark", "--id", "secret-name", "--as", "known"),
        ("mark", "--id", "secret-name", "--as", "new"),
        ("mark", "--id", "secret-name", "--as", "delivered"),
        ("mark", "--id", "alpha-1", "--as", "delivered"),
        ("mark", "--id", "alpha-1", "--as", "new"),
        ("accept-access", "--access", "team-a"),
        ("accept-access", "--access", ""),
    ],
)
def test_refused_commands_write_nothing_and_print_no_name(monitor, args):
    monitor.check("alpha-1", "alpha-2")
    before = snapshot(monitor)
    assert command(monitor, *args) == 2
    assert snapshot(monitor) == before
    assert "secret-name" not in monitor.stderr and "alpha" not in monitor.stderr


def test_commands_need_an_existing_state(tmp_path, capsys):
    state = str(tmp_path / "absent.json")
    assert mod.main(["mark", "--state", state, "--id", "x", "--as", "known"]) == 2
    assert mod.main(["accept-access", "--state", state, "--access", "a"]) == 2
    assert not list(tmp_path.iterdir())


def undelivered(monitor):
    return monitor.stdout.split("undelivered=")[1].split()[0]


def test_an_unmarked_name_is_offered_again_until_delivery_is_confirmed(monitor):
    for _ in range(2):  # an interrupted hand-over marks nothing
        output = monitor.check("alpha-1", "alpha-2")
        assert [entry["delivered"] for entry in output["candidates"]] == [False]
        assert undelivered(monitor) == "1"
    assert command(monitor, "mark", "--id", "alpha-2", "--as", "delivered") == 0
    before = snapshot(monitor)
    assert command(monitor, "mark", "--id", "alpha-2", "--as", "delivered") == 0
    output = monitor.check("alpha-1", "alpha-2")
    assert [entry["delivered"] for entry in output["candidates"]] == [True]
    assert undelivered(monitor) == "0" and snapshot(monitor) == before


def test_mark_new_hands_a_waiting_name_over_again(monitor):
    monitor.check("alpha-1", "alpha-2")
    before = snapshot(monitor)
    assert command(monitor, "mark", "--id", "alpha-2", "--as", "new") == 0
    assert snapshot(monitor) == before
    command(monitor, "mark", "--id", "alpha-2", "--as", "delivered")
    assert command(monitor, "mark", "--id", "alpha-2", "--as", "new") == 0
    monitor.check("alpha-1", "alpha-2")
    assert undelivered(monitor) == "1"
    command(monitor, "mark", "--id", "alpha-2", "--as", "delivered")
    assert command(monitor, "mark", "--id", "alpha-2", "--as", "known") == 0
    assert monitor.stored()["delivered"] == []
    assert monitor.check("alpha-1", "alpha-2")["candidates"] == []


def test_a_held_name_cannot_be_marked_delivered(monitor):
    monitor.check("alpha-1", "mystery-1")
    before = snapshot(monitor)
    assert command(monitor, "mark", "--id", "mystery-1", "--as", "delivered") == 2
    assert snapshot(monitor) == before


def test_undelivered_counts_only_reported_names(monitor):
    monitor.check("alpha-1", "alpha-2")
    write_json(monitor.catalog, {"alpha-2": {"mode": "embedding"}})
    assert monitor.check("alpha-1", "alpha-2")["candidates"] == []
    assert undelivered(monitor) == "0"


def test_a_hold_is_counted_as_new_only_once(monitor):
    for expected in ("1", "0"):
        monitor.check("alpha-1", "mystery-1")
        assert f"held=1\nnewly_held={expected}\ncatalog=ok\n" in monitor.stdout


def test_accept_access_takes_only_the_proposed_label(monitor):
    monitor.check("alpha-1", "alpha-2", access="team-b")
    assert command(monitor, "accept-access", "--access", "team-c") == 2
    assert command(monitor, "accept-access", "--access", "team-b") == 0
    stored = monitor.stored()
    assert (stored["access"], stored["proposed_access"]) == ("team-b", None)
    output = monitor.check("alpha-1", "alpha-2", "alpha-3", access="team-b")
    assert ids(output) == ["alpha-3"]
    assert reasons(output) == {"alpha-2": "visibility_changed"}


# --- Task 6: the shared replay of pull request 1654 ---

FIXTURES = Path(__file__).resolve().parent / "fixtures"
NEW_IDS = ["claude-opus-5-6", "claude-sonnet-5-6"]


def fixture(name):
    return json.loads((FIXTURES / name).read_text())


def replay(tmp_path, listed, reference=None, state=None):
    """Run a check of one fixture list; return the output file."""
    if state is None:
        state = make_state(tmp_path, reference=reference or fixture("reference.json"))
    out = tmp_path / "out.json"
    args = ["check", "--state", str(state), "--access", "team-a", "--out", str(out)]
    args += ["--listing", str(listed)]
    args += ["--catalog", str(FIXTURES / "catalog-5-6.json")]
    mod.main(args)
    return json.loads(out.read_text())


def without_times(output):
    output.pop("checked_at")
    for entry in output["candidates"]:
        entry.pop("first_seen")
    return output


def test_replay_reports_opus_and_sonnet_5_6_until_marked(tmp_path):
    assert replay(tmp_path, FIXTURES / "listing-before.json")["candidates"] == []
    state = tmp_path / "state.json"
    output = replay(tmp_path, FIXTURES / "listing-5-6.json", state=state)
    assert without_times(output) == without_times(fixture("candidates-5-6.json"))
    for name in NEW_IDS:
        args = ["mark", "--state", str(state), "--id", name, "--as", "known"]
        assert mod.main(args) == 0
    output = replay(tmp_path, FIXTURES / "listing-5-6.json", state=state)
    assert output["candidates"] == [] and output["held"] == []


def test_replay_with_the_names_already_known_reports_nothing(tmp_path):
    reference = fixture("reference.json")
    reference["ids"] += NEW_IDS
    output = replay(tmp_path, FIXTURES / "listing-5-6.json", reference=reference)
    assert output["result"] == "ok" and output["candidates"] == []


def test_menu_names_and_context_markers_are_never_candidates(tmp_path):
    menu = tmp_path / "menu.json"
    menu.write_bytes(
        listing("claude-opus-5-6", "claude-gw-tier1a[1m]", "claude-gw-gpt-6.1-sol")
    )
    output = replay(tmp_path, menu)
    assert (output["result"], output["candidates"]) == ("failed", [])
    marked = tmp_path / "marked.json"
    marked.write_bytes(listing("claude-opus-5-5", "claude-opus-5-6[1m]"))
    output = replay(tmp_path, marked, state=tmp_path / "state.json")
    assert (output["result"], output["candidates"]) == ("ok", [])


# --- A waiting name is re-checked, and a contradictory state is refused ---


@pytest.mark.parametrize(
    ("catalog", "reason", "status"),
    [
        ({"alpha-2": {"mode": "image_generation"}}, "not_chat", "ineligible"),
        (
            {"a/alpha-2": CHAT, "b/alpha-2": {"mode": "embedding"}},
            "kind_unknown",
            "held",
        ),
        ({}, "kind_unknown", "held"),
        ("not json", "kind_unknown", "held"),
        (None, "kind_unknown", "held"),
    ],
)
def test_a_waiting_name_is_emitted_only_while_the_catalog_says_chat(
    monitor, catalog, reason, status
):
    first = monitor.check("alpha-1", "alpha-2")
    before = snapshot(monitor)
    if isinstance(catalog, str):
        monitor.catalog.write_text(catalog)
    elif catalog is not None:
        write_json(monitor.catalog, catalog)
    args = {"catalog": catalog is not None}
    output = monitor.check("alpha-1", "alpha-2", **args)
    assert monitor.code == 0 and output["candidates"] == []
    assert reasons(output) == {"alpha-2": reason}
    named = monitor.check("alpha-1", "alpha-2", extra=("--id", "alpha-2"), **args)
    assert named["candidates"] == [] and named["named"]["status"] == status
    assert snapshot(monitor) == before
    write_json(monitor.catalog, CATALOG)
    assert monitor.check("alpha-1", "alpha-2")["candidates"] == first["candidates"]
    assert snapshot(monitor) == before


TIME = "2026-12-20T00:00:00+00:00"


@pytest.mark.parametrize(
    "change",
    [
        {"pending": {"beta-unused-1": TIME}},
        {"pending": {"beta-unused-1": "not a time"}},
        {"pending": {"alpha-2": "not a time"}},
        {"pending": {"alpha-2": "2026-12-20T00:00:00"}},
        {"pending": {"": TIME}},
        {"held": {"alpha-1": "kind_unknown"}},
        {"held": {"": "kind_unknown"}},
        {"pending": {"alpha-2": TIME}, "held": {"alpha-2": "kind_unknown"}},
        {"known": ["alpha-1", "alpha-1"]},
        {"reference_observed_at": "yesterday"},
        {"schema": True},
        {"delivered": None},
        {"delivered": ["alpha-2"]},
        {"pending": {"alpha-2": TIME}, "delivered": ["alpha-2", "alpha-2"]},
    ],
)
def test_a_contradictory_state_is_refused_without_any_change(monitor, change):
    monitor.check("alpha-1", "alpha-3")
    payload = {**monitor.stored(), "pending": {}, **change}
    write_json(monitor.state, payload)
    before = snapshot(monitor)
    listed = ("alpha-1", "alpha-2", "alpha-3", "beta-unused-1")
    assert monitor.check(*listed) is None
    assert monitor.code == 2 and monitor.stdout == ""
    assert "alpha" not in monitor.stderr and "beta" not in monitor.stderr
    assert command(monitor, "mark", "--id", "alpha-1", "--as", "known") == 2
    assert snapshot(monitor) == before
