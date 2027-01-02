"""The ask relay and its safety net (issue 980): ledger, relay, precheck, installer.

Every test uses a fake sweep, a fake sender and a fake Orca runner, so no process starts and no
real Orca is touched.
"""

from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import commands, decision_ingest, net, relay, store
from superclaude.cli.asks.decision_store import Failure, Source, read_source
from superclaude.cli.sweep import ledger as run_ledger

# The fixtures of the sweep tests (only the ones the real-sweep test below asks for, none of the
# autouse ones, which would change every test of this file).
from tests.sweep.conftest import (  # noqa: F401
    fixed_now,
    patch_git,
    patch_orca,
    sweep_home,
    sweep_root,
)
from tests.sweep.test_relay_contract import _run_sweep

NOW = datetime(2026, 11, 8, 12, 0, tzinfo=timezone.utc)
RUN = "run_0123456789ab"


def an_ask(
    ask_id: str = "ask1:S1:rec:u-1#0", question: str = "Merge PR 12?", **kw
) -> dict:
    base = {
        "ask_id": ask_id,
        "kind": "marker",
        "row_id": "transcript:S1",
        "question": question,
        "options": [],
        "project_key": OWN_KEY,
    }
    base.update(kw)
    return base


ROOT = "/home/w/worktrees/IronClaude/issue-980"
OWN_KEY = "-home-w-worktrees-IronClaude-issue-980"
SIBLING_KEY = "-home-w-worktrees-IronClaude-issue-981"
FOREIGN_KEY = "-home-w-worktrees-OtherProject-issue-5"


def payload_of(
    tmp_path: Path, asks: list[dict], *, unknown: bool = False, sources=()
) -> dict:
    report = tmp_path / "report.md"
    report.write_text(
        "## Asks\n" + ("Ask coverage unknown: x\n" if unknown else "ok\n")
    )
    return {
        "asks": asks,
        "scope": {"runs": [RUN], "root": ROOT},
        "sources": list(sources),
        "report_path": str(report),
    }


def test_only_the_destination_projects_asks_are_kept(tmp_path):
    # The layout the sweep sees: a main checkout whose `.git` knows the worktree `issue-980`, the
    # worktree folder `<tmp>/worktrees/IronClaude` holding both workers, and a `.git` pointer file
    # in `issue-980` (the root). `project_scope` reads the pointer, so the sibling `issue-981`
    # is found through the worktree folder.
    top = tmp_path.resolve()
    main = top / "IronClaude"
    (main / ".git" / "worktrees" / "issue-980").mkdir(parents=True)
    base = top / "worktrees"
    root = base / "IronClaude" / "issue-980"
    sibling = base / "IronClaude" / "issue-981"
    lookalike = (
        base / "IronClaude-tools" / "issue-5"
    )  # same prefix once `/` becomes `-`
    for folder in (root, sibling, lookalike):
        folder.mkdir(parents=True)
    (root / ".git").write_text(f"gitdir: {main}/.git/worktrees/issue-980\n")
    key = relay._project_key
    asks = [
        an_ask(
            "ask1:A:rec:u#0", project_key=key(str(root))
        ),  # the checkout's own project
        an_ask("ask1:B:rec:u#0", project_key=key(str(sibling))),  # a sibling worktree
        an_ask("ask1:C:rec:u#0", project_key=FOREIGN_KEY),  # another project
        an_ask("ask1:F:rec:u#0", project_key=key(str(lookalike))),  # prefix look-alike
        an_ask("ask1:D:tu:t", project_key=None, row_id="orca:term_1"),  # Run worker
        an_ask("ask1:E:tu:t", project_key=None, row_id="transcript:E"),  # unknown owner
    ]
    payload = payload_of(tmp_path, asks)
    payload["scope"]["root"] = str(root)
    kept = relay.own_project_asks(payload)
    assert [a["ask_id"] for a in kept] == [
        "ask1:A:rec:u#0",
        "ask1:B:rec:u#0",
        "ask1:D:tu:t",
    ]
    no_root = payload_of(tmp_path, asks)
    no_root["scope"] = {"runs": [RUN]}
    assert [a["ask_id"] for a in relay.own_project_asks(no_root)] == ["ask1:D:tu:t"]


def test_a_main_checkout_root_keeps_the_asks_of_its_worktrees(tmp_path):
    # The engine tick runs with `--root <main checkout>`: the workers sit in `<parent>/worktrees/<name>`,
    # which is not beside the root (issue 1399, Codex finding on PR 1410).
    main = tmp_path / "IronClaude"
    (main / ".git").mkdir(parents=True)
    worker = tmp_path / "worktrees" / "IronClaude" / "issue-7"
    lookalike = tmp_path / "worktrees" / "IronClaude-tools" / "issue-5"
    for folder in (worker, lookalike):
        folder.mkdir(parents=True)
    key = relay._project_key
    asks = [
        an_ask("ask1:A:rec:u#0", project_key=key(str(worker))),
        an_ask("ask1:B:rec:u#0", project_key=key(str(lookalike))),
        an_ask("ask1:C:rec:u#0", project_key=FOREIGN_KEY),
    ]
    payload = payload_of(tmp_path, asks)
    payload["scope"]["root"] = str(main)
    assert [a["ask_id"] for a in relay.own_project_asks(payload)] == ["ask1:A:rec:u#0"]
    assert key(str(worker)) in relay.own_project_keys(payload)


def _build_project_layout(tmp_path: Path) -> tuple[Path, Path, Path, Path]:
    """One project beside an unrelated one, all under ``tmp_path`` (the paths are resolved).

    Returns ``(main, worker, other, foreign_worker)``: the main checkout ``IronClaude`` (its ``.git``
    folder knows the worktree ``issue-7``), the worker worktree ``worktrees/IronClaude/issue-7``
    (a ``.git`` pointer file leads to that admin folder), the unrelated project ``OtherProject``
    beside the main checkout (its own ``.git`` folder) and its worker ``worktrees/OtherProject/issue-9``.
    """
    top = tmp_path.resolve()
    main = top / "IronClaude"
    worker = top / "worktrees" / "IronClaude" / "issue-7"
    other = top / "OtherProject"
    foreign = top / "worktrees" / "OtherProject" / "issue-9"
    for project, tree, name in ((main, worker, "issue-7"), (other, foreign, "issue-9")):
        (project / ".git" / "worktrees" / name).mkdir(parents=True)
        tree.mkdir(parents=True)
        (tree / ".git").write_text(f"gitdir: {project}/.git/worktrees/{name}\n")
    return main, worker, other, foreign


def test_main_checkout_root_keeps_workers_and_drops_other_projects(tmp_path):
    # Issue 1238: from the main checkout, a worker ask under `<tmp>/worktrees/<Project>/<worker>`
    # is kept and the ask of another project beside the main checkout is dropped.
    main, worker, other, foreign = _build_project_layout(tmp_path)
    key = relay._project_key
    asks = [
        an_ask("ask1:W:rec:u#0", project_key=key(str(worker))),
        an_ask("ask1:M:rec:u#0", project_key=key(str(main))),
        an_ask("ask1:O:rec:u#0", project_key=key(str(other))),
        an_ask("ask1:X:rec:u#0", project_key=key(str(foreign))),
    ]
    payload = payload_of(tmp_path, asks)
    payload["scope"]["root"] = str(main)
    assert [a["ask_id"] for a in relay.own_project_asks(payload)] == [
        "ask1:W:rec:u#0",
        "ask1:M:rec:u#0",
    ]


def test_own_project_keys_are_the_same_from_the_main_root_and_a_worker_root(tmp_path):
    # Issue 1238 (REQ-1238001): the answer comes from the sweep's project scope, so it does not
    # depend on which checkout runs the relay. The equality holds for a worker that is a direct
    # child of the worktree folder.
    main, worker, other, _foreign = _build_project_layout(tmp_path)
    keys = {}
    for name, root in (("main", main), ("worker", worker)):
        payload = payload_of(tmp_path, [])
        payload["scope"]["root"] = str(root)
        keys[name] = relay.own_project_keys(payload)
    assert keys["main"] == keys["worker"]
    key = relay._project_key
    assert key(str(other)) not in keys["main"]
    assert key(str(main.parent)) not in keys["main"]  # the folder of all main checkouts


def test_a_worker_root_keeps_the_main_checkouts_ask_and_drops_other_projects(tmp_path):
    main, worker, other, foreign = _build_project_layout(tmp_path)
    key = relay._project_key
    asks = [
        an_ask("ask1:M:rec:u#0", project_key=key(str(main))),
        an_ask("ask1:W:rec:u#0", project_key=key(str(worker))),
        an_ask("ask1:O:rec:u#0", project_key=key(str(other))),
        an_ask("ask1:X:rec:u#0", project_key=key(str(foreign))),
    ]
    payload = payload_of(tmp_path, asks)
    payload["scope"]["root"] = str(worker)
    assert [a["ask_id"] for a in relay.own_project_asks(payload)] == [
        "ask1:M:rec:u#0",
        "ask1:W:rec:u#0",
    ]


def _keys_from(tmp_path: Path, root: Path) -> frozenset[str]:
    payload = payload_of(tmp_path, [])
    payload["scope"]["root"] = str(root)
    return relay.own_project_keys(payload)


def test_lookalike_folders_are_dropped_from_both_roots(tmp_path):
    main, worker, _other, _foreign = _build_project_layout(tmp_path)
    beside = main.parent / "IronClaude-tools"  # same prefix once `/` becomes `-`
    tools_worker = main.parent / "worktrees" / "IronClaude-tools" / "issue-5"
    for folder in (beside, tools_worker):
        folder.mkdir(parents=True)
    key = relay._project_key
    for root in (main, worker):
        keys = _keys_from(tmp_path, root)
        assert key(str(worker)) in keys
        assert key(str(beside)) not in keys
        assert key(str(tools_worker)) not in keys


def _collision_asks(tmp_path: Path) -> tuple[Path, list[dict]]:
    """The exact collision of PR 1569: the owned child `worktrees/IronClaude/tools-issue-5` and the
    foreign `worktrees/IronClaude-tools/issue-5` encode to one project key. Returns the main
    checkout and three asks: the owned child's, the foreign folder's, and an old one (no folder)."""
    main, worker, _other, _foreign = _build_project_layout(tmp_path)
    owned = worker.parent / "tools-issue-5"
    foreign = main.parent / "worktrees" / "IronClaude-tools" / "issue-5"
    for folder in (owned, foreign):
        folder.mkdir(parents=True)
    key = relay._project_key
    assert key(str(owned)) == key(str(foreign))
    assert key(str(owned)) in _keys_from(tmp_path, main)
    shared = key(str(owned))
    return main, [
        an_ask("ask1:O:rec:u#0", project_key=shared, project_folder=str(owned)),
        an_ask("ask1:F:rec:u#0", project_key=shared, project_folder=str(foreign)),
        an_ask("ask1:OLD:rec:u#0", project_key=shared),
    ]


@pytest.mark.parametrize("from_worker", [False, True])
def test_a_key_collision_keeps_the_owned_folder_and_drops_the_foreign_one(
    tmp_path, from_worker
):
    # Issue 1238: the ask carries the transcript's real folder, so the relay compares real folders
    # and the foreign folder is not relayed although its key is in the owned set.
    main, asks = _collision_asks(tmp_path)
    payload = payload_of(tmp_path, asks)
    payload["scope"]["root"] = str(
        main.parent / "worktrees" / "IronClaude" / "issue-7" if from_worker else main
    )
    ids = [a["ask_id"] for a in relay.own_project_asks(payload)]
    assert "ask1:O:rec:u#0" in ids
    assert "ask1:F:rec:u#0" not in ids
    assert (
        "ask1:OLD:rec:u#0" in ids
    )  # an old ask without the folder is judged by its key, as before


def test_an_expired_ask_of_the_foreign_folder_is_not_listed(tmp_path):
    main, asks = _collision_asks(tmp_path)
    payload = payload_of(tmp_path, [{**a, "expired": True} for a in asks])
    payload["scope"]["root"] = str(main)
    assert relay.expired_asks(payload) == ["ask1:O:rec:u#0", "ask1:OLD:rec:u#0"]


@pytest.mark.parametrize("folder", [123, ["x"], "relative/dir", "", "/etc/elsewhere"])
def test_an_ask_with_an_unusable_project_folder_is_dropped(tmp_path, folder):
    main, worker, _other, _foreign = _build_project_layout(tmp_path)
    payload = payload_of(
        tmp_path,
        [
            an_ask(
                "ask1:X:rec:u#0",
                project_key=relay._project_key(str(worker)),
                project_folder=folder,
            )
        ],
    )
    payload["scope"]["root"] = str(main)
    assert relay.own_project_asks(payload) == []


def test_a_main_checkout_with_no_worktree_folder_raises_nothing(tmp_path):
    # Built inline: a `.git` folder, and no `worktrees/IronClaude` folder to list.
    main = tmp_path.resolve() / "IronClaude"
    (main / ".git").mkdir(parents=True)
    key = relay._project_key
    assert _keys_from(tmp_path, main) == {
        key(str(main)),
        key(str(main.parent / "worktrees" / "IronClaude")),
    }


@pytest.mark.parametrize("pointer", [None, "not a gitdir line\n"])
def test_a_root_without_a_usable_git_yields_only_its_own_key(tmp_path, pointer):
    # Built inline: no `.git` (None) or a `.git` file whose first line is not `gitdir: ...`.
    root = tmp_path.resolve() / "worktrees" / "IronClaude" / "issue-3"
    (root.parent / "issue-4").mkdir(parents=True)  # a folder beside it stays out
    root.mkdir()
    if pointer is not None:
        (root / ".git").write_text(pointer)
    assert _keys_from(tmp_path, root) == {relay._project_key(str(root))}


def test_a_symlinked_worker_root_adds_only_the_links_own_key(tmp_path):
    # Built inline: the link lives beside the main checkout, outside the worktree folder.
    main, worker, _other, _foreign = _build_project_layout(tmp_path)
    link = tmp_path.resolve() / "link-to-issue-7"
    link.symlink_to(worker, target_is_directory=True)
    link_key = relay._project_key(str(link))
    linked = _keys_from(tmp_path, link)
    assert link_key in linked
    assert linked - {link_key} == _keys_from(tmp_path, worker)


def test_a_linked_worktree_outside_the_worktree_folder_keeps_its_own_key(tmp_path):
    # Built inline: a worktree of the main checkout that lives in `<tmp>/elsewhere`.
    main, worker, other, _foreign = _build_project_layout(tmp_path)
    (main / ".git" / "worktrees" / "issue-8").mkdir()
    external = tmp_path.resolve() / "elsewhere" / "issue-8"
    external.mkdir(parents=True)
    (external / ".git").write_text(f"gitdir: {main}/.git/worktrees/issue-8\n")
    key = relay._project_key
    keys = _keys_from(tmp_path, external)
    assert keys == {
        key(str(external)),
        key(str(main)),
        key(str(main.parent / "worktrees" / "IronClaude")),
        key(str(worker)),
    }
    assert key(str(other)) not in keys and key(str(external.parent)) not in keys


def test_keyless_rows_keep_their_behaviour_from_both_roots(tmp_path):
    # An `orca:` row with no project key is kept, a `transcript:` row with no key is dropped, and
    # a payload with no `scope.root` keeps only the `orca:` row (REQ-1238003).
    main, worker, _other, _foreign = _build_project_layout(tmp_path)
    asks = [
        an_ask("ask1:D:tu:t", project_key=None, row_id="orca:term_1"),
        an_ask("ask1:E:tu:t", project_key=None, row_id="transcript:E"),
    ]
    for root in (main, worker):
        payload = payload_of(tmp_path, asks)
        payload["scope"]["root"] = str(root)
        assert [a["ask_id"] for a in relay.own_project_asks(payload)] == ["ask1:D:tu:t"]
    no_root = payload_of(tmp_path, asks)
    no_root["scope"] = {"runs": [RUN]}
    assert [a["ask_id"] for a in relay.own_project_asks(no_root)] == ["ask1:D:tu:t"]


def test_a_foreign_stored_row_stays_pending_and_an_own_row_closes(tmp_path, files):
    # Rows already stored under a foreign key are not migrated: a complete scan from the main
    # root closes only the row of this project's key (the worker's) and leaves the foreign one.
    ledger_file, run_file = files
    main, worker, other, _foreign = _build_project_layout(tmp_path)
    own_id, foreign_id = "ask1:W:rec:u#0", "ask1:O:rec:u#0"
    store.observe(
        ledger_file,
        [
            an_ask(own_id, project_key=relay._project_key(str(worker))),
            an_ask(foreign_id, project_key=relay._project_key(str(other))),
        ],
        NOW,
        True,
        run_id=RUN,
    )
    payload = payload_of(tmp_path, [])
    payload["scope"]["root"] = str(main)
    relay.check(NOW, ledger_file, run_file, sweep_of(payload))
    assert row_of(ledger_file, foreign_id)["resolution"] == "pending"
    assert row_of(ledger_file, own_id)["resolution"] == "reply_observed"


def test_a_foreign_ask_is_never_recorded_or_sent(tmp_path, files):
    ledger_file, run_ledger_file = files
    payload = payload_of(tmp_path, [an_ask("ask1:C:rec:u#0", project_key=FOREIGN_KEY)])
    sent = []
    summary = relay.send(
        NOW,
        ledger_file,
        run_ledger_file,
        lambda: (payload, ""),
        lambda *a: sent.append(a) or (True, "m"),
    )
    assert sent == [] and summary["relayed"] == []
    assert store.read_store(ledger_file)["asks"] == {}


@pytest.mark.parametrize(
    "name", ["claude project -home-x", "transcript /home/x/s.jsonl"]
)
def test_an_unreadable_transcript_source_makes_coverage_unknown(tmp_path, name):
    bad = {"name": name, "coverage": "unscanned", "unscanned": "not readable"}
    assert relay.coverage_unknown(payload_of(tmp_path, [], sources=[bad]))
    fine = {"name": name, "coverage": "3 files", "unscanned": None}
    other = {"name": "orca worktree ps", "coverage": "x", "unscanned": "down"}
    assert not relay.coverage_unknown(payload_of(tmp_path, [], sources=[fine, other]))
    broken = payload_of(tmp_path, [])
    del broken["sources"]
    assert relay.coverage_unknown(broken)  # no sources list: fail open


@pytest.mark.parametrize(
    ("coverage", "unknown"),
    [
        ({"complete": True, "unknown_rows": [], "unscanned_sources": []}, False),
        ({"complete": False, "unknown_rows": ["transcript:S9"]}, True),
        ({"complete": "true"}, True),  # not a real boolean
        ({"complete": 1}, True),
        ({}, True),
        ("complete", True),
        (None, True),
    ],
)
@pytest.mark.parametrize("report_says_unknown", [False, True])
def test_the_sweeps_ask_coverage_key_decides_when_it_is_present(
    tmp_path, coverage, unknown, report_says_unknown
):
    payload = payload_of(tmp_path, [], unknown=report_says_unknown)
    payload["ask_coverage"] = coverage
    assert relay.coverage_unknown(payload) is unknown  # the report text is not read


def test_an_older_sweep_without_the_key_is_read_from_the_report_text(tmp_path):
    assert not relay.coverage_unknown(payload_of(tmp_path, []))
    assert relay.coverage_unknown(payload_of(tmp_path, [], unknown=True))


@pytest.fixture
def files(tmp_path):
    ledger_file = tmp_path / "state" / "asks.json"
    run_file = tmp_path / "state" / "run-ledger.json"
    run_file.parent.mkdir(parents=True)
    run_file.write_text(
        json.dumps({"version": 1, "generated_at": "2026-11-08T11:00:00Z", "runs": []})
    )
    return ledger_file, run_file


# --- the ledger ------------------------------------------------------------------------


def test_a_new_ask_is_open_and_pending_and_seen_twice_is_one_row(files):
    ledger_file, _ = files
    first = store.observe(ledger_file, [an_ask()], NOW, True)
    again = store.observe(ledger_file, [an_ask()], NOW + timedelta(minutes=5), True)
    rows = store.read_store(ledger_file)["asks"]
    assert first["new"] == ["ask1:S1:rec:u-1#0"] and again["new"] == []
    row = rows["ask1:S1:rec:u-1#0"]
    assert (row["delivery"], row["resolution"]) == ("open", "pending")
    assert row["first_seen"] == "2026-11-08T12:00:00Z"
    assert row["last_seen"] == "2026-11-08T12:05:00Z"


def test_a_missing_ask_is_resolved_only_by_a_complete_scan(files):
    ledger_file, _ = files
    store.observe(ledger_file, [an_ask()], NOW, True)
    store.observe(ledger_file, [], NOW, False)  # unknown coverage clears nothing
    assert (
        store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]["resolution"]
        == "pending"
    )
    done = store.observe(ledger_file, [], NOW, True)
    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
    assert (
        done["resolved"] == ["ask1:S1:rec:u-1#0"]
        and row["resolution"] == "reply_observed"
    )
    assert store.pending_relays(ledger_file, NOW) == []


S9_ASK = "ask1:S9:rec:u-9#0"


def test_an_excluded_sessions_unseen_ask_closes_as_coverage_excluded_not_as_an_answer(
    files,
):
    ledger_file, _ = files
    s9 = an_ask(S9_ASK, row_id="transcript:S9")
    store.observe(ledger_file, [s9, an_ask()], NOW, True)
    done = store.observe(ledger_file, [], NOW, True, excluded={"transcript:S9"})
    rows = store.read_store(ledger_file)["asks"]
    assert done["excluded"] == [S9_ASK]  # closed by the exclusion, not as an answer
    assert done["resolved"] == ["ask1:S1:rec:u-1#0"]  # another session: a real closing
    assert rows[S9_ASK]["resolution"] == "coverage_excluded"
    assert rows[S9_ASK]["resolved_at"] == "2026-11-08T12:00:00Z"
    assert rows["ask1:S1:rec:u-1#0"]["resolution"] == "reply_observed"
    assert store.pending_relays(ledger_file, NOW) == []


def test_an_ask_stored_under_an_orca_row_is_excluded_through_its_session(files):
    ledger_file, _ = files
    orca_ask = an_ask(S9_ASK, row_id="orca:D1")  # first seen on the worker's Orca row
    store.observe(ledger_file, [orca_ask], NOW, True)
    done = store.observe(ledger_file, [], NOW, True, excluded={"transcript:S9"})
    assert done["excluded"] == [S9_ASK] and done["resolved"] == []
    row = store.read_store(ledger_file)["asks"][S9_ASK]
    assert row["resolution"] == "coverage_excluded"


def test_an_exclusion_closes_nothing_on_an_incomplete_scan(files):
    ledger_file, _ = files
    store.observe(ledger_file, [an_ask(S9_ASK, row_id="transcript:S9")], NOW, True)
    done = store.observe(ledger_file, [], NOW, False, excluded={"transcript:S9"})
    assert done["excluded"] == [] and done["resolved"] == []
    assert store.read_store(ledger_file)["asks"][S9_ASK]["resolution"] == "pending"


def test_a_coverage_excluded_ask_seen_again_is_pending_again(files):
    ledger_file, _ = files
    s9 = an_ask(S9_ASK, row_id="transcript:S9")
    store.observe(ledger_file, [s9], NOW, True)
    store.observe(ledger_file, [], NOW, True, excluded={"transcript:S9"})
    store.observe(ledger_file, [s9], NOW + timedelta(minutes=5), True)
    row = store.read_store(ledger_file)["asks"][S9_ASK]
    assert row["resolution"] == "pending" and "resolved_at" not in row


def test_the_same_id_with_another_payload_is_quarantined(files):
    ledger_file, _ = files
    store.observe(ledger_file, [an_ask()], NOW, True)
    store.observe(ledger_file, [an_ask(question="a different question")], NOW, True)
    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
    assert row["conflict"] is True and row["question"] == "Merge PR 12?"
    assert store.pending_relays(ledger_file, NOW) == []


def test_one_pass_takes_the_send_and_a_failed_send_is_retried_as_duplicate_possible(
    files,
):
    ledger_file, _ = files
    ask_id = "ask1:S1:rec:u-1#0"
    store.observe(ledger_file, [an_ask()], NOW, True)
    assert store.begin_relay(ledger_file, ask_id, NOW) is True
    assert (
        store.begin_relay(ledger_file, ask_id, NOW) is False
    )  # a second pass sends nothing
    store.finish_relay(ledger_file, ask_id, NOW, False, None)
    assert store.pending_relays(ledger_file, NOW)[0]["delivery"] == "uncertain"
    assert store.begin_relay(ledger_file, ask_id, NOW) is True
    store.finish_relay(ledger_file, ask_id, NOW, True, "msg_1")
    row = store.read_store(ledger_file)["asks"][ask_id]
    assert (row["delivery"], row["receipt"], row["duplicate_possible"]) == (
        "delivered",
        "msg_1",
        True,
    )
    assert store.pending_relays(ledger_file, NOW) == []


def test_an_expired_relaying_pass_is_taken_over_and_never_counts_as_answered(files):
    ledger_file, _ = files
    ask_id = "ask1:S1:rec:u-1#0"
    store.observe(ledger_file, [an_ask()], NOW, True)
    store.begin_relay(ledger_file, ask_id, NOW)
    later = NOW + timedelta(seconds=store.RELAYING_TTL_S + 1)
    assert store.pending_relays(ledger_file, later)  # the dead pass no longer blocks
    assert store.begin_relay(ledger_file, ask_id, later) is True
    row = store.read_store(ledger_file)["asks"][ask_id]
    assert row["duplicate_possible"] is True and row["resolution"] == "pending"


# --- a damaged ledger file is set aside, never overwritten -------------------------------

DAMAGED = [
    pytest.param(b"{not json", id="not-json"),
    pytest.param(b"[1, 2]", id="not-an-object"),
    pytest.param(b'{"version": 2, "asks": {}}', id="wrong-version"),
    pytest.param(b'{"version": 1, "asks": []}', id="asks-not-an-object"),
    pytest.param(b"\xff\xfe\x00", id="not-utf8"),
]


def invalid_files(ledger_file):
    return sorted(ledger_file.parent.glob(f"{ledger_file.name}.invalid-*"))


@pytest.mark.parametrize("content", DAMAGED)
def test_a_damaged_ledger_is_renamed_not_overwritten_and_new_rows_are_duplicate_possible(
    tmp_path, files, content
):
    ledger_file, _ = files
    assert ledger_file.is_relative_to(tmp_path)
    ledger_file.parent.mkdir(parents=True, exist_ok=True)
    ledger_file.write_bytes(content)
    # readers still see an empty ledger and never rename anything
    assert store.read_store(ledger_file) == {"version": 1, "asks": {}}
    assert ledger_file.read_bytes() == content and invalid_files(ledger_file) == []
    done = store.observe(ledger_file, [an_ask()], NOW, True)
    (kept,) = invalid_files(ledger_file)
    assert kept.name == "asks.json.invalid-20261108T120000Z"
    assert kept.read_bytes() == content  # the damaged bytes are kept whole
    assert done["new"] == ["ask1:S1:rec:u-1#0"]
    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
    assert row["duplicate_possible"] is True
    assert "[ASK-RELAY]" in relay.format_body(row)
    assert "may already have been sent" in relay.format_body(row)


def test_an_existing_invalid_file_is_never_overwritten(tmp_path, files):
    ledger_file, _ = files
    assert ledger_file.is_relative_to(tmp_path)
    ledger_file.parent.mkdir(parents=True, exist_ok=True)
    for i, content in enumerate([b"first damage", b"second damage", b"third damage"]):
        ledger_file.write_bytes(content)
        store.observe(ledger_file, [], NOW, True)  # same second every time
        assert len(invalid_files(ledger_file)) == i + 1  # each one is a new file
    assert sorted(f.read_bytes() for f in invalid_files(ledger_file)) == [
        b"first damage",
        b"second damage",
        b"third damage",
    ]


def test_a_missing_ledger_is_not_renamed_and_its_rows_carry_no_flag(tmp_path, files):
    ledger_file, _ = files
    assert ledger_file.is_relative_to(tmp_path)
    store.observe(ledger_file, [an_ask()], NOW, True)
    assert invalid_files(ledger_file) == []
    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
    assert "duplicate_possible" not in row


def test_a_valid_ledger_is_untouched_by_the_recovery_step(tmp_path, files):
    ledger_file, _ = files
    assert ledger_file.is_relative_to(tmp_path)
    store.observe(ledger_file, [an_ask()], NOW, True)
    before = ledger_file.read_bytes()
    store.observe(ledger_file, [an_ask()], NOW, True)  # nothing new to say
    assert ledger_file.read_bytes() == before
    assert invalid_files(ledger_file) == []
    store.observe(ledger_file, [an_ask(S9_ASK, row_id="transcript:S9")], NOW, True)
    rows = store.read_store(ledger_file)["asks"]
    assert all("duplicate_possible" not in r for r in rows.values())
    assert invalid_files(ledger_file) == []


def test_a_successful_receipt_still_suppresses_a_second_send_and_adds_no_key(
    tmp_path, files
):
    ledger_file, _ = files
    assert ledger_file.is_relative_to(tmp_path)
    ask_id = "ask1:S1:rec:u-1#0"
    store.observe(ledger_file, [an_ask()], NOW, True)
    assert store.begin_relay(ledger_file, ask_id, NOW) is True
    store.finish_relay(ledger_file, ask_id, NOW, True, "msg_1")
    store.observe(ledger_file, [an_ask()], NOW + timedelta(minutes=5), True)
    assert store.begin_relay(ledger_file, ask_id, NOW) is False
    assert store.pending_relays(ledger_file, NOW) == []
    row = store.read_store(ledger_file)["asks"][ask_id]
    assert (row["delivery"], row["receipt"]) == ("delivered", "msg_1")
    assert set(row) == {
        "ask_id",
        "kind",
        "row_id",
        "question",
        "options",
        "payload_hash",
        "project_key",
        "first_seen",
        "last_seen",
        "run_id",
        "delivery",
        "resolution",
        "delivered_at",
        "receipt",
        # the three fields issue 1298 added to every row; issue 989 adds none
        "source_path",
        "repairs",
        "quality",
    }
    assert invalid_files(ledger_file) == []


@pytest.mark.parametrize("call", ["begin", "finish"])
def test_the_relay_writers_never_save_over_a_damaged_ledger(tmp_path, files, call):
    ledger_file, _ = files
    assert ledger_file.is_relative_to(tmp_path)
    ledger_file.parent.mkdir(parents=True, exist_ok=True)
    ledger_file.write_bytes(b"{broken")
    if call == "begin":
        assert store.begin_relay(ledger_file, "ask1:S1:rec:u-1#0", NOW) is False
    else:
        store.finish_relay(ledger_file, "ask1:S1:rec:u-1#0", NOW, True, "msg_1")
    assert ledger_file.read_bytes() == b"{broken"


# --- the precheck and the relay -----------------------------------------------------------


def sweep_of(payload):
    return lambda: (payload, "")


def test_check_exits_1_only_for_a_complete_scan_with_nothing_to_relay(tmp_path, files):
    ledger_file, run_file = files
    empty = payload_of(tmp_path, [])
    assert relay.check(NOW, ledger_file, run_file, sweep_of(empty)) == 1
    assert (
        relay.check(
            NOW, ledger_file, run_file, sweep_of(payload_of(tmp_path, [an_ask()]))
        )
        == 0
    )


def test_check_fails_open_on_a_failed_scan_unknown_coverage_or_an_error(
    tmp_path, files
):
    ledger_file, run_file = files
    assert (
        relay.check(NOW, ledger_file, run_file, lambda: (None, "sweep exited 1")) == 0
    )
    unknown = payload_of(tmp_path, [], unknown=True)
    assert relay.check(NOW, ledger_file, run_file, sweep_of(unknown)) == 0
    broken = {"asks": [{"no_id": 1}], "scope": {"runs": [RUN]}, "report_path": "x"}
    assert relay.check(NOW, ledger_file, run_file, sweep_of(broken)) == 0
    missing_report = {
        "asks": [],
        "scope": {"runs": [RUN]},
        "report_path": str(tmp_path / "gone.md"),
    }
    assert relay.check(NOW, ledger_file, run_file, sweep_of(missing_report)) == 0


def test_a_complete_scan_records_the_time_and_an_incomplete_one_does_not(
    tmp_path, files
):
    ledger_file, run_file = files
    relay.check(
        NOW, ledger_file, run_file, sweep_of(payload_of(tmp_path, [], unknown=True))
    )
    assert run_ledger.last_scan(run_file) is None
    relay.check(NOW, ledger_file, run_file, sweep_of(payload_of(tmp_path, [])))
    assert run_ledger.last_scan(run_file) == NOW


def excluded_payload(tmp_path, excluded):
    """A complete sweep (no unknown row) that left ``excluded`` session rows out (issue 1285)."""
    payload = payload_of(tmp_path, [])
    payload["ask_coverage"] = {
        "complete": True,
        "unknown_rows": [],
        "excluded_rows": excluded,
        "unscanned_sources": [],
    }
    return payload


@pytest.mark.parametrize("stored_run", [None, RUN], ids=["no-run-row", "run-row"])
def test_check_exits_1_when_only_an_excluded_session_held_an_ask_and_closes_it(
    tmp_path, files, stored_run
):
    ledger_file, run_file = files
    s9 = an_ask(S9_ASK, row_id="transcript:S9")
    store.observe(ledger_file, [s9], NOW, True, run_id=stored_run)
    payload = excluded_payload(tmp_path, ["transcript:S9"])
    assert relay.check(NOW, ledger_file, run_file, sweep_of(payload)) == 1
    row = store.read_store(ledger_file)["asks"][S9_ASK]
    assert row["resolution"] == "coverage_excluded"


def test_check_closes_a_no_run_pending_row_absent_from_a_complete_scan_and_exits_1(
    tmp_path, files
):
    ledger_file, run_file = files
    store.observe(ledger_file, [an_ask()], NOW, True)  # stored with no Run
    assert (
        relay.check(NOW, ledger_file, run_file, sweep_of(payload_of(tmp_path, []))) == 1
    )
    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
    assert row["resolution"] == "reply_observed"


@pytest.mark.parametrize(
    ("coverage", "exit_code"),
    [
        (None, 0),  # not a dict: coverage unknown, so the precheck runs the agent
        ("complete", 0),  # not a dict: coverage unknown
        ({"complete": True}, 1),  # no excluded_rows key
        ({"complete": True, "excluded_rows": None}, 1),
        (
            {"complete": True, "excluded_rows": "transcript:S9"},
            1,
        ),  # a string, not a list
    ],
)
def test_a_malformed_excluded_rows_acts_like_an_empty_set_and_never_raises(
    tmp_path, files, coverage, exit_code
):
    ledger_file, run_file = files
    payload = payload_of(tmp_path, [])
    payload["ask_coverage"] = coverage
    assert relay.excluded_rows(payload) == frozenset()
    assert relay.check(NOW, ledger_file, run_file, sweep_of(payload)) == exit_code


def test_excluded_rows_of_a_payload_without_ask_coverage_is_empty(tmp_path):
    assert relay.excluded_rows(payload_of(tmp_path, [])) == frozenset()


def test_send_relays_each_ask_once_with_the_question_and_options_in_order(
    tmp_path, files
):
    ledger_file, run_file = files
    sent: list[tuple] = []

    def sender(run_id, subject, body):
        sent.append((run_id, subject, body))
        return True, "msg_7"

    ask = an_ask(
        "ask1:S2:tu:toolu_7",
        "Push merge?",
        kind="selection",
        options=[
            {"label": "Yes", "description": "push now"},
            {"label": "No", "description": ""},
        ],
    )
    payload = payload_of(tmp_path, [an_ask(), ask])
    first = relay.send(NOW, ledger_file, run_file, sweep_of(payload), sender)
    second = relay.send(
        NOW + timedelta(minutes=5), ledger_file, run_file, sweep_of(payload), sender
    )
    assert sorted(first["relayed"]) == ["ask1:S1:rec:u-1#0", "ask1:S2:tu:toolu_7"]
    assert (
        second["relayed"] == [] and len(sent) == 2
    )  # a delivered ask is not sent again
    run_id, subject, body = next(s for s in sent if "toolu_7" in s[2])
    assert (run_id, subject) == (RUN, "Ask relay")
    assert body.splitlines()[0] == "[ASK-RELAY] ask1:S2:tu:toolu_7"
    assert (
        body.index("1. Yes - push now") < body.index("2. No") and "Push merge?" in body
    )
    assert first["scan"] == "complete" and first["last_scan_recorded"] is True


# --- the short code on the relay body (issue 989, requirements 7.5) ---------------------


def ledgered(tmp_path: Path, *asks: dict, record: bool = True):
    """One registered worktree under ``tmp_path``, a scan of ``asks`` of it and its ``SourceMap``.

    With ``record`` the scan is written to the decision ledger first, as the engine tick does.
    """
    work = tmp_path.resolve() / "worktrees" / "issue-989"
    work.mkdir(parents=True)
    assert tmp_path.resolve() in work.parents  # every writable root is temporary
    sources = decision_ingest.SourceMap(
        [Source(work.name, work)], Failure("coordinator_checkout_missing")
    )
    key = relay._project_key(str(work))
    payload = payload_of(tmp_path, [{**a, "project_key": key} for a in asks])
    payload["scope"]["root"] = str(work)
    if record:
        written = decision_ingest.record_scan(payload, NOW, sources=sources)
        assert written.asked == len(asks) and not written.unwritten
    return work, sources, payload


def sent_bodies(files, payload, sources) -> dict[str, str]:
    """Run ``relay.send`` with a spy for the Orca send; ``{ask id: body}`` of what it sent."""
    ledger_file, run_file = files
    bodies: dict[str, str] = {}

    def spy(run_id, subject, body):
        bodies[body.splitlines()[0].removeprefix("[ASK-RELAY] ")] = body
        return True, "msg_1"

    out = relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), spy, sources=sources
    )
    assert sorted(out["relayed"]) == sorted(bodies)
    return bodies


def stored_code(work: Path, ask_id: str) -> str:
    events = read_source(work / ".dev" / "decisions" / "issue-989.jsonl").events
    (asked,) = [e for e in events if e["event"] == "asked" and e["ask_id"] == ask_id]
    return asked["code"]


def test_format_body_adds_the_code_to_line_2_only_and_is_unchanged_without_one():
    row = {
        **an_ask(
            "ask1:S2:tu:toolu_7",
            "Push merge?",
            options=[{"label": "Yes", "description": "go"}, {"label": "No"}],
        ),
        "first_seen": "2026-11-08T12:00:00Z",
    }
    plain = relay.format_body(row)
    assert relay.format_body(row, None) == relay.format_body(row, "") == plain
    coded = relay.format_body(row, "q-0a1b2c").splitlines()
    plain_lines = plain.splitlines()
    assert coded[0] == plain_lines[0] == "[ASK-RELAY] ask1:S2:tu:toolu_7"
    assert coded[1] == plain_lines[1] + "  Code: q-0a1b2c"
    assert coded[2:] == plain_lines[2:]  # question and options word for word


def test_a_relayed_body_shows_the_ledger_code_on_line_2_and_changes_nothing_else(
    tmp_path, files
):
    ask = an_ask(
        "ask1:S2:tu:toolu_7",
        "Push merge?",
        kind="selection",
        options=[
            {"label": "Yes", "description": "push now"},
            {"label": "No", "description": ""},
        ],
    )
    work, sources, payload = ledgered(tmp_path, ask)
    body = sent_bodies(files, payload, sources)[ask["ask_id"]]
    row = store.read_store(files[0])["asks"][ask["ask_id"]]
    code = stored_code(work, ask["ask_id"])
    lines, plain = body.splitlines(), relay.format_body(row).splitlines()
    assert code.startswith("q-") and lines[1].endswith(f"  Code: {code}")
    assert lines[0] == plain[0] == "[ASK-RELAY] ask1:S2:tu:toolu_7"
    assert lines[1] == plain[1] + f"  Code: {code}"
    assert lines[2:] == plain[2:] and "1. Yes - push now" in lines and "2. No" in lines


def test_a_body_with_no_ledger_line_is_byte_identical_to_the_old_body(tmp_path, files):
    ask = an_ask("ask1:S2:tu:toolu_7", "Push merge?")
    _, sources, payload = ledgered(
        tmp_path, ask, record=False
    )  # the ledger is unwritten
    body = sent_bodies(files, payload, sources)[ask["ask_id"]]
    row = store.read_store(files[0])["asks"][ask["ask_id"]]
    assert body == relay.format_body(row) and "Code:" not in body


def test_a_body_with_no_source_map_or_a_damaged_ledger_has_no_code_and_the_send_goes_out(
    tmp_path, files
):
    ask = an_ask("ask1:S2:tu:toolu_7", "Push merge?")
    work, sources, payload = ledgered(tmp_path, ask)
    ledger = work / ".dev" / "decisions" / "issue-989.jsonl"
    ledger.write_bytes(b"not json\n")  # the only line is damaged
    assert decision_ingest.asked_code(ask, sources) is None
    assert decision_ingest.asked_code(ask, None) is None
    bodies = sent_bodies(files, payload, sources)
    row = store.read_store(files[0])["asks"][ask["ask_id"]]
    assert bodies[ask["ask_id"]] == relay.format_body(row)


def test_the_code_on_the_body_is_the_code_of_the_asked_event_of_that_ask(
    tmp_path, files
):
    one = an_ask("ask1:S1:rec:u-1#0", "First?")
    two = an_ask("ask1:S1:rec:u-2#0", "Second?")
    work, sources, payload = ledgered(tmp_path, one, two)
    bodies = sent_bodies(files, payload, sources)
    codes = {a["ask_id"]: stored_code(work, a["ask_id"]) for a in (one, two)}
    assert len(set(codes.values())) == 2
    for ask_id, code in codes.items():
        assert bodies[ask_id].splitlines()[1].endswith(f"  Code: {code}")
        # a key of no registered worktree falls to Coordinator.jsonl, which holds no such line
        assert decision_ingest.asked_code(an_ask(ask_id), sources) is None
    row_key = {"ask_id": one["ask_id"], "project_key": relay._project_key(str(work))}
    assert decision_ingest.asked_code(row_key, sources) == codes[one["ask_id"]]


def send_summary(files, payload: dict) -> dict:
    ledger_file, run_file = files
    return relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
    )


def test_send_reports_the_unknown_row_count_of_an_incomplete_scan(tmp_path, files):
    """Issue 1142: a coverage-unknown summary says how many rows made the scan unknown."""
    payload = payload_of(tmp_path, [], unknown=True)
    payload["ask_coverage"] = {
        "complete": False,
        "unknown_rows": ["transcript:a", "transcript:b"],
        "unscanned_sources": [],
    }
    out = send_summary(files, payload)
    assert out["scan"] == "coverage-unknown" and out["unknown_rows"] == 2
    assert {"relayed", "failed", "skipped"} <= set(out)  # the other keys are unchanged


def test_send_has_no_unknown_row_count_for_a_complete_scan(tmp_path, files):
    payload = payload_of(tmp_path, [])
    payload["ask_coverage"] = {
        "complete": True,
        "unknown_rows": [],
        "unscanned_sources": [],
    }
    out = send_summary(files, payload)
    assert out["scan"] == "complete" and "unknown_rows" not in out


def test_send_has_no_unknown_row_count_without_a_usable_ask_coverage(tmp_path, files):
    older = payload_of(
        tmp_path, [], unknown=True
    )  # an older sweep: no ask_coverage key
    out = send_summary(files, older)
    assert out["scan"] == "coverage-unknown" and "unknown_rows" not in out
    malformed = payload_of(tmp_path, [])
    malformed["ask_coverage"] = {"complete": False, "unknown_rows": "none"}
    out = send_summary(files, malformed)
    assert out["scan"] == "coverage-unknown" and "unknown_rows" not in out


def test_a_refused_send_is_reported_and_retried_on_the_next_pass(tmp_path, files):
    ledger_file, run_file = files
    payload = payload_of(tmp_path, [an_ask()])
    bad = relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (False, None)
    )
    assert [f["ask_id"] for f in bad["failed"]] == ["ask1:S1:rec:u-1#0"]
    good = relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
    )
    assert good["relayed"] == ["ask1:S1:rec:u-1#0"]


def test_send_with_no_single_run_sends_nothing_and_says_so(tmp_path, files):
    ledger_file, run_file = files
    payload = payload_of(tmp_path, [an_ask()])
    payload["scope"]["runs"] = [RUN, "run_ffffffffffff"]
    out = relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
    )
    assert (
        out["relayed"] == []
        and out["failed"][0]["reason"] == "no single Run to send to"
    )


def test_send_with_a_given_run_id_stamps_and_sends_to_that_run_when_the_scan_holds_two(
    tmp_path, files
):
    ledger_file, run_file = files
    other = "run_ffffffffffff"
    payload = payload_of(tmp_path, [an_ask()])
    payload["scope"]["runs"] = [RUN, other]  # two Runs: the scan alone names none
    sent: list[tuple] = []

    def sender(run_id, subject, body):
        sent.append((run_id, subject))
        return True, "msg_1"

    out = relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), sender, run_id=other
    )

    assert out["relayed"] == ["ask1:S1:rec:u-1#0"] and out["failed"] == []
    assert sent == [(other, "Ask relay")]
    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
    assert row["run_id"] == other  # the ask is stamped with the given Run


def test_send_skips_an_ask_and_leaves_it_open_when_ready_says_no(tmp_path, files):
    ledger_file, run_file = files
    payload = payload_of(tmp_path, [an_ask()])
    sent: list[tuple] = []
    out = relay.send(
        NOW,
        ledger_file,
        run_file,
        sweep_of(payload),
        lambda *a: sent.append(a) or (True, "m"),
        ready=lambda: False,
    )

    assert out["deferred"] == ["ask1:S1:rec:u-1#0"] and out["relayed"] == []
    assert out["skipped"] == []
    assert sent == []  # no send started
    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
    assert row["delivery"] == "open"  # begin_relay was never called


# --- an ask of a session idle over 72 hours is not relayed (issue 1452, owner ruling D2) ---------------

STALE = "ask1:S5:rec:u-5#0"


def stale_ask(ask_id: str = STALE, **kw) -> dict:
    """An ask the sweep marked expired: its session was last active more than 72 hours ago."""
    return an_ask(
        ask_id, "Still waiting?", **{"row_id": "transcript:S5", "expired": True, **kw}
    )


def send_nothing(sent: list):
    return lambda *a: sent.append(a) or (True, "m")


def test_stale_ask_is_dropped_by_own_project_asks_and_one_without_the_key_is_kept(
    tmp_path,
):
    asks = [
        stale_ask(),
        an_ask("ask1:S1:rec:u-1#0"),  # no expired key: an older sweep
        an_ask("ask1:S2:rec:u-2#0", expired=False),
        an_ask("ask1:S3:rec:u-3#0", expired="yes"),  # not a boolean: not expired
    ]
    kept = [a["ask_id"] for a in relay.own_project_asks(payload_of(tmp_path, asks))]
    assert kept == ["ask1:S1:rec:u-1#0", "ask1:S2:rec:u-2#0", "ask1:S3:rec:u-3#0"]


def test_stale_record_scan_writes_no_asked_event_for_an_expired_ask(tmp_path):
    work, sources, payload = ledgered(tmp_path, stale_ask(), record=False)
    written = decision_ingest.record_scan(payload, NOW, sources=sources)
    assert written.asked == 0 and not written.unwritten
    assert not (work / ".dev" / "decisions" / "issue-989.jsonl").exists()


def test_stale_scan_closes_the_already_pending_row_as_coverage_excluded(
    tmp_path, files
):
    ledger_file, run_file = files
    pending = an_ask(STALE, row_id="transcript:S5")
    store.observe(ledger_file, [pending], NOW, True, run_id=RUN)
    payload = payload_of(tmp_path, [stale_ask()])
    assert relay.check(NOW, ledger_file, run_file, sweep_of(payload)) == 1
    row = store.read_store(ledger_file)["asks"][STALE]
    assert row["resolution"] == "coverage_excluded"  # never reply_observed


def test_stale_undelivered_row_is_not_sent_on_an_incomplete_scan_and_is_listed_in_summary_expired(
    tmp_path, files
):
    ledger_file, run_file = files
    store.observe(
        ledger_file, [an_ask(STALE, row_id="transcript:S5")], NOW, True, run_id=RUN
    )
    payload = payload_of(tmp_path, [stale_ask()], unknown=True)
    sent: list = []
    out = relay.send(NOW, ledger_file, run_file, sweep_of(payload), send_nothing(sent))
    assert sent == [] and out["relayed"] == [] and out["expired"] == [STALE]
    assert store.read_store(ledger_file)["asks"][STALE]["resolution"] == "pending"


def test_stale_expiry_is_kept_when_a_later_incomplete_sweep_omits_the_session(
    tmp_path, files
):
    ledger_file, run_file = files
    store.observe(
        ledger_file, [an_ask(STALE, row_id="transcript:S5")], NOW, True, run_id=RUN
    )
    first = payload_of(tmp_path, [stale_ask()], unknown=True)
    second = payload_of(tmp_path, [], unknown=True)  # the transcript could not be read
    sent: list = []
    relay.send(NOW, ledger_file, run_file, sweep_of(first), send_nothing(sent))
    out = relay.send(
        NOW + timedelta(minutes=5),
        ledger_file,
        run_file,
        sweep_of(second),
        send_nothing(sent),
    )
    assert sent == [] and out["relayed"] == [] and out["expired"] == [STALE]
    row = store.read_store(ledger_file)["asks"][STALE]
    assert row["resolution"] == "pending" and row["expired_at"]
    assert (
        relay.check(NOW, ledger_file, run_file, sweep_of(second)) == 0
    )  # not complete


def test_stale_expiry_marker_is_cleared_when_the_ask_is_listed_again_as_not_expired(
    tmp_path, files
):
    ledger_file, run_file = files
    store.observe(
        ledger_file, [an_ask(STALE, row_id="transcript:S5")], NOW, True, run_id=RUN
    )
    sent: list = []
    relay.send(
        NOW,
        ledger_file,
        run_file,
        sweep_of(payload_of(tmp_path, [stale_ask()], unknown=True)),
        send_nothing(sent),
    )
    assert "expired_at" in store.read_store(ledger_file)["asks"][STALE]
    # the session wakes: an incomplete sweep lists the ask without the expired flag
    awake = payload_of(tmp_path, [an_ask(STALE, row_id="transcript:S5")], unknown=True)
    out = relay.send(
        NOW + timedelta(minutes=5),
        ledger_file,
        run_file,
        sweep_of(awake),
        send_nothing(sent),
    )
    assert out["relayed"] == [STALE] and out["expired"] == [] and len(sent) == 1
    assert "expired_at" not in store.read_store(ledger_file)["asks"][STALE]


def test_stale_marked_row_closes_as_coverage_excluded_when_a_complete_sweep_omits_the_session(
    tmp_path, files
):
    ledger_file, run_file = files
    store.observe(
        ledger_file, [an_ask(STALE, row_id="transcript:S5")], NOW, True, run_id=RUN
    )
    first = payload_of(tmp_path, [stale_ask()], unknown=True)  # marks the row
    relay.send(NOW, ledger_file, run_file, sweep_of(first), send_nothing([]))
    assert "expired_at" in store.read_store(ledger_file)["asks"][STALE]
    # a later COMPLETE sweep no longer names the session at all
    relay.check(
        NOW + timedelta(minutes=5),
        ledger_file,
        run_file,
        sweep_of(payload_of(tmp_path, [])),
    )
    row = store.read_store(ledger_file)["asks"][STALE]
    assert row["resolution"] == "coverage_excluded"  # idle is not an answer


def test_stale_orca_row_is_skipped_through_its_session(tmp_path, files):
    ledger_file, run_file = files
    store.observe(
        ledger_file, [an_ask(STALE, row_id="orca:D5")], NOW, True, run_id=RUN
    )  # first stored on the worker's Orca row; the sweep names it by its transcript now
    payload = payload_of(tmp_path, [stale_ask()], unknown=True)
    sent: list = []
    out = relay.send(NOW, ledger_file, run_file, sweep_of(payload), send_nothing(sent))
    assert sent == [] and out["expired"] == [STALE]


def test_stale_transcript_row_is_skipped_when_the_sweep_names_it_as_orca(
    tmp_path, files
):
    ledger_file, run_file = files
    store.observe(
        ledger_file, [an_ask(STALE, row_id="transcript:S5")], NOW, True, run_id=RUN
    )
    payload = payload_of(
        tmp_path, [stale_ask(row_id="orca:D5")], unknown=True
    )  # the sweep now holds the ask on an Orca row
    sent: list = []
    out = relay.send(NOW, ledger_file, run_file, sweep_of(payload), send_nothing(sent))
    assert sent == [] and out["expired"] == [STALE]


def test_stale_session_that_wakes_again_returns_to_pending_and_a_delivered_ask_is_not_sent_twice(
    tmp_path, files
):
    ledger_file, run_file = files
    delivered, waiting = "ask1:S5:rec:u-5#0", "ask1:S5:rec:u-6#0"
    both = [
        an_ask(delivered, row_id="transcript:S5"),
        an_ask(waiting, row_id="transcript:S5"),
    ]
    store.observe(ledger_file, both, NOW, True, run_id=RUN)
    assert store.begin_relay(ledger_file, delivered, NOW)
    store.finish_relay(ledger_file, delivered, NOW, True, "msg_1")
    idle = payload_of(tmp_path, [stale_ask(delivered), stale_ask(waiting)])
    relay.check(NOW, ledger_file, run_file, sweep_of(idle))
    rows = store.read_store(ledger_file)["asks"]
    assert {rows[i]["resolution"] for i in (delivered, waiting)} == {
        "coverage_excluded"
    }
    sent: list = []
    out = relay.send(
        NOW + timedelta(minutes=5),
        ledger_file,
        run_file,
        sweep_of(payload_of(tmp_path, both)),
        send_nothing(sent),
    )
    assert (
        out["relayed"] == [waiting] and len(sent) == 1
    )  # the delivered ask is not sent twice
    rows = store.read_store(ledger_file)["asks"]
    assert rows[delivered]["resolution"] == "pending"
    assert rows[delivered]["delivery"] == "delivered"


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"asks": None},
        {"asks": "transcript:S1"},
        {
            "asks": [
                None,
                5,
                "x",
                {"expired": True},  # no row id and no ask id
                {"expired": 1, "row_id": "transcript:S1"},
                {"expired": "true", "row_id": "transcript:S2"},
                {"expired": True, "row_id": 7, "ask_id": 9},
            ]
        },
    ],
    ids=["no-asks", "none", "not-a-list", "entries-that-are-not-expired-asks"],
)
def test_stale_expired_rows_returns_an_empty_set_for_malformed_input(payload):
    assert relay.expired_rows(payload) == frozenset()


def test_five_equal_marker_copies_from_a_transcript_relay_exactly_one_message(
    tmp_path, files
):
    from superclaude.cli.engine.clock import parse_time
    from superclaude.cli.sweep.asks import detect_asks

    question = "DECISION NEEDED: Which rollout order should the release train use?"
    records = []
    for k in range(5):  # five equal copies with an injected wake record after each
        records.append(
            {
                "type": "assistant",
                "uuid": f"a-{k}",
                "sessionId": "S1",
                "timestamp": f"2026-11-08T11:{2 * k:02d}:00.000Z",
                "message": {
                    "role": "assistant",
                    "content": [{"type": "text", "text": question}],
                },
            }
        )
        records.append(
            {
                "type": "user",
                "uuid": f"m-{k}",
                "sessionId": "S1",
                "isMeta": True,
                "timestamp": f"2026-11-08T11:{2 * k + 1:02d}:00.000Z",
                "message": {
                    "role": "user",
                    "content": [{"type": "text", "text": "wake up"}],
                },
            }
        )
    found = detect_asks(records, "S1", parse_time)
    assert [a.ask_id for a in found] == ["ask1:S1:rec:a-0#0"]
    payload = payload_of(
        tmp_path, [an_ask(a.ask_id, a.question, kind=a.kind) for a in found]
    )
    ledger_file, run_file = files
    sent: list = []
    out = relay.send(NOW, ledger_file, run_file, sweep_of(payload), send_nothing(sent))
    assert len(sent) == 1 and out["relayed"] == ["ask1:S1:rec:a-0#0"]


def test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed(
    tmp_path,
    files,
    sweep_root,  # noqa: F811
    patch_orca,  # noqa: F811
    patch_git,  # noqa: F811
    monkeypatch,
    fixed_now,  # noqa: F811
):
    """The payload is a real ``sweep run`` of a transcript whose last activity is 73 hours before
    ``now`` (the helper of tests/sweep/test_relay_contract.py): nothing is sent and
    ``summary["expired"]`` names the ask."""
    monkeypatch.setenv(
        "SUPERCLAUDE_RUN_LEDGER", str(tmp_path / "no-run-ledger" / "run-ledger.json")
    )
    payload = _run_sweep(
        sweep_root, patch_orca, patch_git, monkeypatch, fixed_now, timedelta(hours=73)
    )
    (ask,) = payload["asks"]
    assert ask["expired"] is True
    ledger_file, run_file = files
    sent: list = []
    out = relay.send(
        fixed_now, ledger_file, run_file, sweep_of(payload), send_nothing(sent)
    )
    assert sent == [] and out["relayed"] == []
    assert out["expired"] == [ask["ask_id"]]
    assert relay.own_project_asks(payload) == []
    assert relay.expired_rows(payload) >= {ask["row_id"]}


def test_a_failed_scan_sends_nothing(files):
    ledger_file, run_file = files
    out = relay.send(
        NOW,
        ledger_file,
        run_file,
        lambda: (None, "sweep exited 2"),
        lambda *a: (True, "m"),
    )
    assert (
        out["scan"] == "failed"
        and out["reason"] == "sweep exited 2"
        and out["relayed"] == []
    )


def test_orca_send_builds_the_run_escalation_and_reads_the_receipt(monkeypatch):
    seen = {}

    def runner(args):
        seen["args"] = args
        return 0, json.dumps({"ok": True, "result": {"id": "msg_9"}})

    monkeypatch.setattr(relay, "orca_runner", runner)
    assert relay.orca_send(RUN, "Ask relay", "body") == (True, "msg_9")
    args = seen["args"]
    assert args[:2] == ["orchestration", "send"]
    assert args[args.index("--to") + 1] == f"run:{RUN}"
    # not "escalation": Orca refuses that type from a sender that is no active Dispatch
    assert args[args.index("--type") + 1] == "status"
    # a process with no terminal (the engine tick) needs a sender name, or Orca refuses the send
    assert args[args.index("--from") + 1] == "ask-relay"
    monkeypatch.setattr(relay, "orca_runner", lambda a: (1, ""))
    assert relay.orca_send(RUN, "s", "b") == (False, None)


# --- retiring the old automation (issue 1399) ---------------------------------------------------


class FakeOrca:
    """An Orca whose automation list a test can change between calls."""

    def __init__(self, rows, fail_remove=False):
        self.rows = rows
        self.calls: list[list[str]] = []
        self.fail_remove = fail_remove

    def __call__(self, args):
        self.calls.append(args)
        if args[:2] == ["automations", "list"]:
            return 0, json.dumps(
                {"ok": True, "result": {"automations": list(self.rows)}}
            )
        if args[:2] == ["automations", "remove"]:
            if self.fail_remove:
                return 1, ""
            self.rows[:] = [r for r in self.rows if r.get("id") != args[2]]
            return 0, json.dumps({"ok": True, "result": {}})
        return 1, ""

    def removes(self):
        return [c for c in self.calls if c[:2] == ["automations", "remove"]]

    def writes(self):
        return [c for c in self.calls if c[:2] != ["automations", "list"]]


def job(job_id="auto_old", **over):
    return {"id": job_id, "name": net.NET_NAME, "enabled": True, **over}


def test_retire_removes_the_job_by_its_id_and_a_second_run_finds_nothing():
    orca = FakeOrca([job(), {"id": "auto_other", "name": "other", "enabled": True}])
    assert net.retire_net(orca) == {"status": "removed", "ids": ["auto_old"]}
    assert orca.removes() == [["automations", "remove", "auto_old"]]
    assert [r["id"] for r in orca.rows] == [
        "auto_other"
    ]  # another job is never touched
    assert net.retire_net(orca) == {"status": "absent"}
    assert len(orca.removes()) == 1  # the second run removed nothing


def test_retire_removes_a_disabled_job_too_and_every_job_of_the_name():
    orca = FakeOrca([job("a", enabled=False), job("b")])
    out = net.retire_net(orca)
    assert out == {"status": "removed", "ids": ["a", "b"]}
    assert orca.rows == []


def test_retire_dry_run_removes_nothing():
    orca = FakeOrca([job()])
    assert net.retire_net(orca, dry_run=True) == {
        "status": "would-remove",
        "ids": ["auto_old"],
    }
    assert orca.writes() == [] and len(orca.rows) == 1


def test_a_failed_list_or_a_row_without_an_id_removes_nothing():
    seen = []

    def unreadable(argv):
        seen.append(argv)
        return 1, "not json"

    assert net.retire_net(unreadable)["status"] == "failed"
    assert [c for c in seen if c[:2] != ["automations", "list"]] == []
    orca = FakeOrca([{"name": net.NET_NAME, "enabled": True}])
    out = net.retire_net(orca)
    assert out["status"] == "failed" and "no usable id" in out["reason"]
    assert orca.writes() == []


def test_a_job_that_stays_listed_after_its_removal_is_a_failure_that_names_it():
    orca = FakeOrca([job()], fail_remove=True)
    out = net.retire_net(orca)
    assert out["status"] == "failed" and out["ids"] == ["auto_old"]
    assert "by hand" in out["reason"]


def test_nothing_in_the_net_module_creates_a_job():
    for name in ("create_args", "install_net", "migrate_net", "TRIGGER", "PROMPT"):
        assert not hasattr(net, name), name
    orca = FakeOrca([])
    net.retire_net(orca)
    net.net_status(orca, None, NOW)
    assert not [c for c in orca.calls if c[:2] == ["automations", "create"]]


def _create_literals(source: str) -> list[int]:
    """Line numbers of list or tuple literals that start "automations", "create"."""
    import ast

    hits = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.List, ast.Tuple)) and len(node.elts) >= 2:
            head = [
                e.value if isinstance(e, ast.Constant) else None for e in node.elts[:2]
            ]
            if head == ["automations", "create"]:
                hits.append(node.lineno)
    return hits


def test_no_source_file_builds_an_automations_create_argv():
    """Issue 1399: the product builds no ``orca automations create`` argv (the paid harness keeps its
    own copy under tests/). A list or tuple literal that starts "automations", "create" fails here."""
    import superclaude

    root = Path(superclaude.__file__).parent
    hits = [
        f"{path.relative_to(root)}:{line}"
        for path in sorted(root.rglob("*.py"))
        for line in _create_literals(path.read_text(encoding="utf-8"))
    ]
    assert hits == []


def test_the_static_scan_sees_a_create_literal():
    assert _create_literals("argv = ['automations', 'create', '--name', x]") == [1]
    assert _create_literals("argv = ('automations', 'create')") == [1]
    assert _create_literals("argv = ['automations', 'list']") == []


def test_the_retire_command_runs_through_the_control_policy(monkeypatch):
    orca = FakeOrca([job()])
    monkeypatch.setattr(commands, "orca_runner", orca)
    result = CliRunner().invoke(commands.asks_group, ["retire-net"])
    assert result.exit_code == 0, result.output
    assert json.loads(result.output) == {"status": "removed", "ids": ["auto_old"]}
    again = CliRunner().invoke(commands.asks_group, ["retire-net"])
    assert again.exit_code == 0 and json.loads(again.output) == {"status": "absent"}
    dry = CliRunner().invoke(commands.asks_group, ["retire-net", "--dry-run"])
    assert dry.exit_code == 0 and json.loads(dry.output) == {"status": "absent"}


def test_the_retire_command_exits_1_when_the_job_cannot_be_removed(monkeypatch):
    monkeypatch.setattr(commands, "orca_runner", FakeOrca([job()], fail_remove=True))
    result = CliRunner().invoke(commands.asks_group, ["retire-net"])
    assert result.exit_code == 1 and json.loads(result.output)["status"] == "failed"


def test_the_asks_group_has_the_relay_retire_status_check_repair_retire_copy_outstanding_answer_decided_and_decide_commands_only():
    assert set(commands.asks_group.commands) == {
        "relay",
        "retire-net",
        "net-status",
        "check",
        "repair",
        "retire-copy",
        "halt-code",
        "verify-relay",
        "outstanding",
        "answer",
        "create-ledger",
        "decided",
        "decide",
    }


def test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names():
    """Issue 1399: `superclaude asks --help` (through the real main group) lists the commands the
    user guides name (issue 1298 adds `check`, issue 989 adds the decision ledger commands), and no
    `install-net`."""
    from superclaude.cli.main import main

    result = CliRunner().invoke(main, ["asks", "--help"])
    assert result.exit_code == 0, result.output
    block = result.output.split("Commands:", 1)[1]
    names = sorted(ln.split()[0] for ln in block.splitlines() if ln.startswith("  "))
    assert names == [
        "answer",
        "check",
        "create-ledger",
        "decide",
        "decided",
        "halt-code",
        "net-status",
        "outstanding",
        "relay",
        "repair",
        "retire-copy",
        "retire-net",
        "verify-relay",
    ]


# --- `asks check` (issue 1298) -------------------------------------------------------------------

VALID_FACT = (
    "DECISION NEEDED: Confirm the rollout order for the release train\n"
    "Category: fact\n"
    "Context: The order was agreed in the planning thread and nothing has changed since then.\n"
    "Evidence: src/superclaude/cli/sweep/ask_format.py\n"
)
OPEN_NO_RECOMMEND = (
    "DECISION NEEDED: Pick the rollout order for the release train\n"
    "Category: open-decision\n"
    "Context: Two orders are possible and the team has not chosen one yet.\n"
    "Options:\n"
    "- First: ship the sweep part before the hook part\n"
    "- Second: ship the hook part before the sweep part\n"
    "Evidence: src/superclaude/cli/sweep/ask_format.py\n"
)


def _run_check(source: str, text: str):
    result = CliRunner().invoke(
        commands.asks_group, ["check", "--stdin", "--source", source], input=text
    )
    return result, json.loads(result.output.strip().splitlines()[-1])


def test_check_accepts_a_valid_block_from_a_stop_message():
    result, out = _run_check("stop", "Some text first.\n\n" + VALID_FACT)
    assert result.exit_code == 0
    assert out["result"] == "valid" and out["blocks"] == 1
    assert out["first_line"].startswith("DECISION NEEDED:") and out["refusal"] == ""
    assert not [f for f in out["findings"] if f["hard"]]


def test_check_reports_an_invalid_block_with_finding_ids_and_a_refusal():
    result, out = _run_check("subagent-stop", OPEN_NO_RECOMMEND)
    assert result.exit_code == 0
    assert out["result"] == "invalid"
    assert "T2" in {f["id"] for f in out["findings"] if f["hard"]}
    assert out["refusal"].startswith("ask-format:")


def test_check_reads_the_question_argument_of_a_bash_command():
    command = "orca orchestration ask --question 'Confirm the rollout order for the release train today'"
    result, out = _run_check("bash", command)
    assert result.exit_code == 0 and out["result"] == "valid" and out["blocks"] == 1


def test_check_reads_a_question_call_as_json():
    payload = json.dumps(
        {
            "questions": [
                {
                    "question": "Which rollout order should we use for the release train?",
                    "options": [
                        {
                            "label": "Sweep first (Recommended)",
                            "description": "ship the sweep part first",
                        },
                        {
                            "label": "Hook first",
                            "description": "ship the hook part first",
                        },
                    ],
                }
            ]
        }
    )
    result, out = _run_check("ask-user", payload)
    assert result.exit_code == 0 and out["result"] == "valid" and out["blocks"] == 1


def test_check_of_a_write_with_input_that_is_not_json_is_unavailable_with_exit_0():
    result, out = _run_check("write", "this is not json")
    assert result.exit_code == 0 and out["result"] == "unavailable"


def test_check_of_a_write_reads_the_content():
    payload = json.dumps({"file_path": "x.md", "content": OPEN_NO_RECOMMEND})
    result, out = _run_check("write", payload)
    assert result.exit_code == 0 and out["result"] == "invalid"


def test_check_of_an_edit_with_a_unique_old_string_checks_the_edited_file(tmp_path):
    target = tmp_path / "hold.md"
    target.write_text("Intro line.\nPLACEHOLDER\n", encoding="utf-8")
    payload = json.dumps(
        {
            "file_path": str(target),
            "old_string": "PLACEHOLDER",
            "new_string": VALID_FACT,
        }
    )
    result, out = _run_check("edit", payload)
    assert result.exit_code == 0 and out["result"] == "valid" and out["blocks"] == 1
    assert "PLACEHOLDER" in target.read_text(encoding="utf-8")  # the command only reads


def _edit_with_root(target, root) -> str:
    return json.dumps(
        {
            "file_path": str(target),
            "old_string": "PLACEHOLDER",
            "new_string": VALID_FACT,
            "root": root,
        }
    )


def test_check_of_an_edit_inside_the_given_root_reads_the_file(tmp_path):
    target = tmp_path / "work" / "hold.md"
    target.parent.mkdir()
    target.write_text("Intro line.\nPLACEHOLDER\n", encoding="utf-8")
    result, out = _run_check("edit", _edit_with_root(target, str(tmp_path / "work")))
    assert result.exit_code == 0 and out["result"] == "valid"


def test_check_of_an_edit_outside_the_given_root_opens_nothing(tmp_path):
    outside = tmp_path / "secret.md"
    outside.write_text("Intro line.\nPLACEHOLDER\n", encoding="utf-8")
    root = tmp_path / "work"
    root.mkdir()
    result, out = _run_check("edit", _edit_with_root(outside, str(root)))
    assert result.exit_code == 0 and out["result"] == "unavailable"


def test_check_of_an_edit_with_an_empty_root_opens_nothing(tmp_path):
    target = tmp_path / "hold.md"
    target.write_text("Intro line.\nPLACEHOLDER\n", encoding="utf-8")
    result, out = _run_check("edit", _edit_with_root(target, ""))
    assert result.exit_code == 0 and out["result"] == "unavailable"


def test_check_of_an_edit_with_an_ambiguous_old_string_is_unavailable(tmp_path):
    target = tmp_path / "hold.md"
    target.write_text("same\nsame\n", encoding="utf-8")
    payload = json.dumps(
        {"file_path": str(target), "old_string": "same", "new_string": VALID_FACT}
    )
    result, out = _run_check("edit", payload)
    assert result.exit_code == 0 and out["result"] == "unavailable"


def test_check_of_an_edit_of_a_missing_file_is_unavailable(tmp_path):
    payload = json.dumps(
        {"file_path": str(tmp_path / "none.md"), "old_string": "a", "new_string": "b"}
    )
    result, out = _run_check("edit", payload)
    assert result.exit_code == 0 and out["result"] == "unavailable"


def test_check_of_an_edit_of_a_file_over_1_mib_is_unavailable(tmp_path):
    target = tmp_path / "big.md"
    target.write_text("A" + "x" * commands.CHECK_MAX_BYTES, encoding="utf-8")
    payload = json.dumps(
        {"file_path": str(target), "old_string": "A", "new_string": "B"}
    )
    result, out = _run_check("edit", payload)
    assert result.exit_code == 0 and out["result"] == "unavailable"


def test_check_of_an_edit_through_a_symlink_is_unavailable(tmp_path):
    real = tmp_path / "real.md"
    real.write_text("Intro line.\nPLACEHOLDER\n", encoding="utf-8")
    link = tmp_path / "link.md"
    link.symlink_to(real)
    payload = json.dumps(
        {"file_path": str(link), "old_string": "PLACEHOLDER", "new_string": VALID_FACT}
    )
    result, out = _run_check("edit", payload)
    assert result.exit_code == 0 and out["result"] == "unavailable"


def test_check_with_input_over_1_mib_is_unavailable():
    result, out = _run_check("stop", "x" * (commands.CHECK_MAX_BYTES + 1))
    assert result.exit_code == 0 and out["result"] == "unavailable"


@pytest.mark.parametrize(
    "args",
    [
        ["check", "--stdin"],
        ["check", "--source", "stop"],
        ["check", "--stdin", "--source", "nonsense"],
    ],
)
def test_check_exits_2_on_a_usage_error(args):
    result = CliRunner().invoke(commands.asks_group, args, input="x")
    assert result.exit_code == 2


def test_net_status_reports_a_leftover_job_and_a_lapsed_scan():
    status = net.net_status(FakeOrca([]), NOW - timedelta(minutes=20), NOW)
    assert (status["engine_module"], status["legacy_job"], status["lapsed"]) == (
        "asks",
        "absent",
        True,
    )
    on = net.net_status(FakeOrca([job()]), NOW - timedelta(minutes=3), NOW)
    assert (on["legacy_job"], on["enabled"], on["lapsed"]) == ("present", True, False)
    never = net.net_status(FakeOrca([job(enabled=None)]), None, NOW)
    assert never["lapsed"] is None and never["last_scan_at"] is None
    unreadable = net.net_status(lambda a: (1, ""), NOW, NOW)
    assert unreadable["legacy_job"] is None and "problem" in unreadable
    # every job of the name counts: a disabled job listed first does not hide an enabled one
    two = net.net_status(
        FakeOrca([job("a", enabled=False), job("b")]), NOW - timedelta(minutes=3), NOW
    )
    assert (two["legacy_job"], two["enabled"]) == ("present", True)
    off = net.net_status(FakeOrca([job(enabled=False)]), NOW, NOW)
    assert off["enabled"] is False


@pytest.mark.parametrize(
    ("rows", "scan_age_min", "exit_code"),
    [
        ([], 3, 0),  # no old job, a recent scan
        (
            [job()],
            3,
            1,
        ),  # an old job that is on would start a session beside the module
        ([job(enabled=False)], 3, 0),  # an old job that is off does no harm
        ([], 20, 1),  # the last complete scan is over the delivery limit
        ([], None, 1),  # no complete scan was ever recorded
        # a disabled job listed before an enabled one cannot hide it (every job of the name counts)
        ([job("a", enabled=False), job("b")], 3, 1),
        ([job("a", enabled=False), job("b", enabled=False)], 3, 0),
        ([job(enabled=None)], 3, 1),  # a job of unknown state is not called harmless
        (
            "unreadable",
            3,
            1,
        ),  # a leftover paid job cannot be called absent when it cannot be seen
    ],
)
def test_net_status_exit_code(monkeypatch, rows, scan_age_min, exit_code):
    when = None if scan_age_min is None else NOW - timedelta(minutes=scan_age_min)
    orca = (lambda argv: (1, "")) if rows == "unreadable" else FakeOrca(list(rows))
    monkeypatch.setattr(commands, "orca_runner", orca)
    monkeypatch.setattr(commands.run_ledger, "last_scan", lambda path: when)
    monkeypatch.setattr(commands, "_now", lambda: NOW)
    result = CliRunner().invoke(commands.asks_group, ["net-status"])
    assert result.exit_code == exit_code, result.output
    # `problem` is printed only when the Orca list could not be read
    assert ("problem" in json.loads(result.output)) == (rows == "unreadable")


# --- the run ledger holds the time of the last complete scan -------------------------------


def test_record_scan_writes_into_the_run_ledger_and_a_rebuild_keeps_it(files):
    _, run_file = files
    assert run_ledger.record_scan(run_file, NOW) is True
    data = run_ledger.read_ledger(run_file)
    assert data["last_scan_at"] == "2026-11-08T12:00:00Z"
    assert (
        data["generated_at"] == "2026-11-08T11:00:00Z"
    )  # the rebuild time is untouched
    rebuilt = {
        "version": 1,
        "generated_at": "2026-11-08T12:30:00Z",
        "runs": [],
        "counts": {},
    }
    merged = run_ledger.merge_hook_entries(rebuilt, data, NOW)
    assert merged["last_scan_at"] == "2026-11-08T12:00:00Z"
    assert "last_scan_at" not in run_ledger.merge_hook_entries(rebuilt, None, NOW)


def test_record_scan_never_creates_a_ledger_and_last_scan_never_raises(tmp_path):
    missing = tmp_path / "none" / "run-ledger.json"
    assert run_ledger.record_scan(missing, NOW) is False
    assert not missing.exists()
    assert run_ledger.last_scan(missing) is None
    bad = tmp_path / "bad.json"
    bad.write_text(
        json.dumps({"version": 1, "generated_at": "x", "runs": [], "last_scan_at": 5})
    )
    assert run_ledger.last_scan(bad) is None


def test_the_ask_ledger_takes_its_own_lock_not_the_run_ledgers(files):
    ledger_file, run_file = files
    store.observe(ledger_file, [an_ask()], NOW, True)
    assert (ledger_file.parent / store.LOCK_NAME).exists()
    assert not (ledger_file.parent / run_ledger.LOCK_NAME).exists()


# --- the command ------------------------------------------------------------------------


def test_the_asks_group_is_registered_and_retire_net_dry_run_prints_the_ids(
    monkeypatch,
):
    from superclaude.cli.main import main

    assert "asks" in main.commands
    monkeypatch.setattr(commands, "orca_runner", FakeOrca([job()]))
    result = CliRunner().invoke(main, ["asks", "retire-net", "--dry-run"])
    assert result.exit_code == 0
    assert json.loads(result.output)["status"] == "would-remove"


def test_relay_needs_a_mode():
    from superclaude.cli.main import main

    result = CliRunner().invoke(main, ["asks", "relay"])
    assert result.exit_code == 2 and "--check or --send" in result.output


def test_run_sweep_passes_the_run_id_to_the_sweep(monkeypatch):
    seen = {}

    def fake_run(argv, **kw):
        seen["argv"] = argv
        return type("P", (), {"returncode": 1, "stdout": "", "stderr": "x"})()

    monkeypatch.setattr(relay.subprocess, "run", fake_run)
    relay.run_sweep("run_abcdef123456")
    assert seen["argv"][1:] == [
        "sweep",
        "run",
        "--json-version",
        "1",
        "--run",
        "run_abcdef123456",
    ]
    relay.run_sweep()
    assert seen["argv"][1:] == ["sweep", "run", "--json-version", "1"]


@pytest.mark.parametrize(
    ("stdout", "reason"),
    [
        pytest.param(
            '{"schema_version": 2, "report_path": "/r.md", "summary": {}}',
            "sweep JSON schema_version is 2, not 1",
            id="compact-object",
        ),
        pytest.param(
            '{"schema_version": true, "asks": []}',
            "sweep JSON schema_version is True, not 1",
            id="version-true",
        ),
        pytest.param(
            '{"asks": []}',
            "sweep JSON schema_version is None, not 1",
            id="no-version",
        ),
        pytest.param(
            '{"schema_version": 1}', "sweep JSON has no asks list", id="no-asks"
        ),
        pytest.param("[]", "sweep JSON has no asks list", id="not-an-object"),
    ],
)
def test_run_sweep_never_reads_another_object_as_an_empty_scan(
    monkeypatch, stdout, reason
):
    calls = []

    def fake_run(argv, **kw):
        calls.append(argv)
        return type("P", (), {"returncode": 0, "stdout": stdout, "stderr": ""})()

    monkeypatch.setattr(relay.subprocess, "run", fake_run)

    assert relay.run_sweep(RUN) == (None, reason)
    assert len(calls) == 1  # no second command


def test_run_sweep_reports_an_older_sweep_that_rejects_the_option(monkeypatch):
    calls = []

    def fake_run(argv, **kw):
        calls.append(argv)
        stderr = "Error: No such option: --json-version\n"
        return type("P", (), {"returncode": 2, "stdout": "", "stderr": stderr})()

    monkeypatch.setattr(relay.subprocess, "run", fake_run)

    assert relay.run_sweep(RUN) == (
        None,
        "sweep exited 2: Error: No such option: --json-version",
    )
    assert len(calls) == 1


def test_run_sweep_puts_no_window_flag_in_the_command_so_the_default_6h_applies(
    monkeypatch,
):
    # The ask net's sweep uses ``commands.DEFAULT_WINDOW`` (6 h); the contract sentence says so (F11).
    seen = {}

    def fake_run(argv, **kw):
        seen["argv"] = argv
        return type("P", (), {"returncode": 1, "stdout": "", "stderr": "x"})()

    monkeypatch.setattr(relay.subprocess, "run", fake_run)
    relay.run_sweep("run_abcdef123456")
    relay.run_sweep()
    assert not any(a.startswith("--window") for a in seen["argv"])


def test_run_sweep_reads_the_asks_of_the_real_sweep_json_with_row_detail(monkeypatch):
    # Issue 706: stand-in sweep process whose stdout is the JSON the changed ``to_json`` writes.
    from superclaude.cli.sweep import report
    from superclaude.cli.sweep.models import (
        CLASSES,
        AskEvidence,
        Classification,
        ClassifiedRow,
        OrcaObservation,
        SafeToClose,
        SessionRow,
        SweepContext,
        SweepResult,
        WorktreeState,
    )

    ctx = SweepContext(
        now=NOW, window=timedelta(hours=6), window_start=NOW - timedelta(hours=6),
        root=Path(ROOT), runs=(RUN,),
    )  # fmt: skip
    ask = AskEvidence(
        ask_id="ask1:S1:rec:u-1#0", kind="marker", question="Merge PR 12?"
    )
    row = ClassifiedRow(
        row=SessionRow(
            id="D1",
            person_started=None,
            orca=OrcaObservation(dispatch="D1", run=RUN, worktree_path=ROOT),
            contract=None,
            transcript_path=None,
            transcript_readable=True,
            last_activity=None,
            gate_policy=None,
            row_id="orca:D1",
            asks=(ask,),
        ),  # fmt: skip
        classification=Classification(
            "waiting on a person", "a", "terminal_ask", "an ask"
        ),
        policy=None,
        safe=SafeToClose("could not determine", "could not determine", "not observed"),
    )
    counts = {name: 0 for name in CLASSES}
    counts["waiting on a person"] = 1
    worktree = WorktreeState(
        path=ROOT, status_read=True, uncommitted=False, unpushed=False,
        dev_tasks_unsaved=False, changed_paths=(), packages=(), shared_package_ids=(),
        frozen=None, branch="ironbelly/issue-980", origin_repo="ironbellyorg/ironclaude",
    )  # fmt: skip
    result = SweepResult(
        rows=(row,), worktrees=(worktree,), waiting_a=("orca:D1",), waiting_b=(),
        summary={"counts": counts, "bound_reached": 0, "visible": 1, "historical": 0,
                 "total": 1, "total_is_lower_bound": True},
        context=ctx, sources=(), orca_available=True, orca_binary="orca", orca_version=None,
        truncated=False, collected_start=NOW, collected_end=NOW,
    )  # fmt: skip
    stdout = json.dumps(report.to_json(result, ctx, "/r.md"))

    def fake_run(argv, **kw):
        return type("P", (), {"returncode": 0, "stdout": stdout, "stderr": ""})()

    monkeypatch.setattr(relay.subprocess, "run", fake_run)
    payload, reason = relay.run_sweep(RUN)
    assert reason == ""
    assert [a["ask_id"] for a in payload["asks"]] == ["ask1:S1:rec:u-1#0"]
    detail = payload["rows"][0]["detail"]
    assert detail["links"]["issue"]["number"] == 980
    assert detail["links"]["issue"]["url"].endswith(
        "/ironbellyorg/ironclaude/issues/980"
    )


def test_a_scan_of_one_run_never_closes_another_runs_ask(tmp_path):
    ledger_file = tmp_path / "asks.json"
    other = an_ask("ask1:O:tu:t", row_id="orca:term_9", project_key=None)
    store.observe(
        ledger_file, [other], NOW, coverage_complete=True, run_id="run_aaaaaaaaaaaa"
    )
    # a later complete scan of ANOTHER Run does not list it: it was never in that scan
    got = store.observe(ledger_file, [], NOW, coverage_complete=True, run_id=RUN)
    assert got["resolved"] == []
    assert (
        store.read_store(ledger_file)["asks"]["ask1:O:tu:t"]["resolution"] == "pending"
    )
    # the scan of its own Run that no longer lists it does close it
    got = store.observe(
        ledger_file, [], NOW, coverage_complete=True, run_id="run_aaaaaaaaaaaa"
    )
    assert got["resolved"] == ["ask1:O:tu:t"]


def test_another_runs_backlog_is_neither_sent_nor_a_reason_to_run(tmp_path, files):
    ledger_file, run_ledger_file = files
    other = an_ask("ask1:O:rec:u#0", project_key=OWN_KEY)
    store.observe(
        ledger_file, [other], NOW, coverage_complete=True, run_id="run_aaaaaaaaaaaa"
    )
    assert store.pending_relays(ledger_file, NOW, RUN) == []
    assert [
        r["ask_id"] for r in store.pending_relays(ledger_file, NOW, "run_aaaaaaaaaaaa")
    ] == ["ask1:O:rec:u#0"]
    payload = payload_of(tmp_path, [])  # this Run's scan sees no asks
    sent = []
    summary = relay.send(
        NOW,
        ledger_file,
        run_ledger_file,
        lambda: (payload, ""),
        lambda *a: sent.append(a) or (True, "m"),
    )
    assert sent == [] and summary["relayed"] == []
    assert relay.check(NOW, ledger_file, run_ledger_file, lambda: (payload, "")) == 1


# --- issue 1324 item (c): a payload without a usable scope.root is unknown coverage -------------


@pytest.mark.parametrize(
    "scope",
    [
        {"runs": [RUN]},  # no root
        {"runs": [RUN], "root": ""},  # empty root
        {"runs": [RUN], "root": 5},  # root that is not a string
        ["x"],  # scope that is not a dict
        "x",
    ],
    ids=["no-root", "empty-root", "non-str-root", "list-scope", "str-scope"],
)
def test_a_payload_without_a_usable_scope_root_is_unknown_coverage(
    tmp_path, files, scope
):
    ledger_file, run_file = files
    payload = payload_of(tmp_path, [])
    payload["ask_coverage"] = {
        "complete": True,
        "unknown_rows": [],
        "excluded_rows": [],
        "unscanned_sources": [],
    }
    payload["scope"] = scope
    assert relay.coverage_unknown(payload) is True
    relay.single_run(payload)  # a scope that is not a dict never raises here
    store.observe(ledger_file, [an_ask()], NOW, True, run_id=RUN)
    # check fails open, records no scan time and closes nothing
    assert relay.check(NOW, ledger_file, run_file, sweep_of(payload)) == 0
    assert run_ledger.last_scan(run_file) is None
    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
    assert row["resolution"] == "pending"
    # send on the same payload reports unknown coverage and raises nothing
    summary = relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
    )
    assert summary["scan"] == "coverage-unknown"
    assert "last_scan_recorded" not in summary
    assert run_ledger.last_scan(run_file) is None


# --- issue 1324 item (a): a scan closes only the rows it could have seen ------------------------

KEY_A, KEY_B, KEY_C = "-key-a", "-key-b", "-key-c"
ASK_A = "ask1:A:rec:u#0"


def row_of(ledger_file, ask_id=ASK_A) -> dict:
    return store.read_store(ledger_file)["asks"][ask_id]


def test_a_scan_closes_only_rows_whose_project_key_it_could_see(tmp_path):
    ledger_file = tmp_path / "asks.json"
    ask = an_ask(ASK_A, project_key=KEY_A)
    store.observe(
        ledger_file, [ask], NOW, True, run_id=RUN, scanned_keys=frozenset({KEY_A})
    )
    assert row_of(ledger_file)["project_key"] == KEY_A
    # a complete scan of another checkout (keys without KEY_A) that does not list the ask
    got = store.observe(
        ledger_file, [], NOW, True, run_id=RUN, scanned_keys=frozenset({KEY_B})
    )
    assert got["resolved"] == [] and row_of(ledger_file)["resolution"] == "pending"
    # a complete scan that could see KEY_A and does not list the ask closes it
    got = store.observe(
        ledger_file, [], NOW, True, run_id=RUN, scanned_keys=frozenset({KEY_A, KEY_C})
    )
    assert got["resolved"] == [ASK_A]


def test_rows_without_a_project_key_keep_closing_and_gain_a_key_when_seen_again(
    tmp_path,
):
    ledger_file = tmp_path / "asks.json"
    worker = an_ask("ask1:W:tu:t", row_id="orca:term_1", project_key=None)
    legacy = an_ask("ask1:L:rec:u#0", project_key=KEY_A)
    store.observe(ledger_file, [worker, legacy], NOW, True, run_id=RUN)
    data = store.read_store(ledger_file)
    data["asks"]["ask1:L:rec:u#0"].pop("project_key")  # a row stored before item (a)
    ledger_file.write_text(json.dumps(data))
    # neither row names a key, so a scan of any checkout closes them as before
    got = store.observe(
        ledger_file, [], NOW, True, run_id=RUN, scanned_keys=frozenset({KEY_B})
    )
    assert sorted(got["resolved"]) == ["ask1:L:rec:u#0", "ask1:W:tu:t"]
    # a legacy row seen again gains its key
    store.observe(ledger_file, [legacy], NOW, True, run_id=RUN)
    assert row_of(ledger_file, "ask1:L:rec:u#0")["project_key"] == KEY_A


def test_a_relay_from_another_checkout_cannot_close_this_roots_transcript_ask(
    tmp_path, files
):
    ledger_file, run_file = files
    root_a = tmp_path / "worktrees" / "IronClaude" / "issue-1"
    root_b = tmp_path / "main" / "IronClaude"
    root_a.mkdir(parents=True)
    root_b.mkdir(parents=True)
    ask = an_ask(ASK_A, project_key=relay._project_key(str(root_a)))

    def payload_for(root, asks):
        payload = payload_of(tmp_path, asks)
        payload["scope"]["root"] = str(root)
        return payload

    assert (
        relay.check(NOW, ledger_file, run_file, sweep_of(payload_for(root_a, [ask])))
        == 0
    )
    # checkout B resolves to the same Run, and its complete scan does not list the ask
    assert (
        relay.check(NOW, ledger_file, run_file, sweep_of(payload_for(root_b, []))) == 0
    )
    assert row_of(ledger_file)["resolution"] == "pending"
    # checkout A's own complete scan that no longer lists the ask closes it
    assert (
        relay.check(NOW, ledger_file, run_file, sweep_of(payload_for(root_a, []))) == 1
    )
    assert row_of(ledger_file)["resolution"] == "reply_observed"


# --- issue 1324 item (d): check stamps last_scan_at only when no send follows --------------------


def test_check_with_a_pending_ask_records_no_scan_time_and_send_then_records_it(
    tmp_path, files
):
    ledger_file, run_file = files
    payload = payload_of(tmp_path, [an_ask()])
    # a complete scan with one unrelayed ask: check exits 0 and must not claim a healthy net
    assert relay.check(NOW, ledger_file, run_file, sweep_of(payload)) == 0
    assert run_ledger.last_scan(run_file) is None
    # the send pass that follows records the time after its own complete scan
    summary = relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
    )
    assert summary["last_scan_recorded"] is True
    assert run_ledger.last_scan(run_file) == NOW


# --- the ask-format fields in the ledger and the relay message (issue 1298, Task 21) --------------------

FIRST_ID = "ask1:S1:rec:u-1#0"
REPAIR_ID = "ask1:S1:rec:u-2#0"


def test_a_new_row_records_the_file_the_quality_list_and_the_repair_link(files):
    ledger_file, _ = files
    ask = an_ask(
        "ask1:S1:tu:toolu_9#0",
        kind="file",
        source_path="/work/holds/hold-1.md",
        quality=["T2", "unannounced"],
        repairs=FIRST_ID,
    )
    store.observe(ledger_file, [ask], NOW, True)
    row = store.read_store(ledger_file)["asks"]["ask1:S1:tu:toolu_9#0"]
    assert row["source_path"] == "/work/holds/hold-1.md"
    assert row["quality"] == ["T2", "unannounced"] and row["repairs"] == FIRST_ID


def test_a_refresh_of_the_new_fields_never_sets_conflict_and_the_hash_is_unchanged(
    files,
):
    ledger_file, _ = files
    plain = an_ask()
    store.observe(ledger_file, [plain], NOW, True)
    # a row stored before the change has none of the three keys
    data = store.read_store(ledger_file)
    for key in ("source_path", "quality", "repairs"):
        data["asks"][FIRST_ID].pop(key, None)
    ledger_file.write_text(json.dumps(data))
    before = store.read_store(ledger_file)["asks"][FIRST_ID]["payload_hash"]
    richer = an_ask(
        source_path="/work/h.md", quality=["T2"], repairs="ask1:S1:rec:u-0#0"
    )
    assert store.payload_hash(richer) == store.payload_hash(plain) == before
    store.observe(ledger_file, [richer], NOW + timedelta(minutes=5), True)
    row = store.read_store(ledger_file)["asks"][FIRST_ID]
    assert "conflict" not in row and row["payload_hash"] == before
    assert row["source_path"] == "/work/h.md" and row["quality"] == ["T2"]
    assert row["repairs"] == "ask1:S1:rec:u-0#0"


def test_a_malformed_ask_and_its_linked_repair_close_only_with_a_persons_reply(
    tmp_path, files
):
    ledger_file, run_file = files
    bad = an_ask(FIRST_ID, "Which order?\nCategory: open-decision", quality=["T2"])
    fixed = an_ask(
        REPAIR_ID, "Which order?\nCategory: open-decision\nContext: x", repairs=FIRST_ID
    )
    bodies: dict[str, str] = {}

    def sender(run_id, subject, body):
        bodies[body.splitlines()[0]] = body
        return True, "m"

    relay.send(
        NOW, ledger_file, run_file, sweep_of(payload_of(tmp_path, [bad])), sender
    )
    both = payload_of(tmp_path, [bad, fixed])
    relay.send(
        NOW + timedelta(minutes=2), ledger_file, run_file, sweep_of(both), sender
    )
    # a complete rescan with both present closes neither: no person's reply record exists yet
    relay.send(
        NOW + timedelta(minutes=4), ledger_file, run_file, sweep_of(both), sender
    )
    rows = store.read_store(ledger_file)["asks"]
    assert rows[FIRST_ID]["resolution"] == "pending" == rows[REPAIR_ID]["resolution"]
    assert "Repair of:" not in bodies[f"[ASK-RELAY] {FIRST_ID}"]
    assert (
        f"Repair of: {FIRST_ID}; the earlier ask also remains pending"
        in bodies[f"[ASK-RELAY] {REPAIR_ID}"]
    )
    # the person replies: both asks leave the scan and close together
    relay.send(
        NOW + timedelta(minutes=6),
        ledger_file,
        run_file,
        sweep_of(payload_of(tmp_path, [])),
        sender,
    )
    rows = store.read_store(ledger_file)["asks"]
    assert (
        rows[FIRST_ID]["resolution"]
        == "reply_observed"
        == rows[REPAIR_ID]["resolution"]
    )


def test_a_rewrite_with_no_link_is_two_rows_and_no_repair_line(tmp_path, files):
    ledger_file, run_file = files
    first = an_ask(FIRST_ID, "Which order?", quality=["T2"])
    second = an_ask(REPAIR_ID, "Which order, please?")
    bodies: list[str] = []
    relay.send(
        NOW,
        ledger_file,
        run_file,
        sweep_of(payload_of(tmp_path, [first, second])),
        lambda r, s, b: (bodies.append(b), (True, "m"))[1],
    )
    assert len(bodies) == 2 and not any("Repair of:" in b for b in bodies)
    rows = store.read_store(ledger_file)["asks"]
    assert rows[REPAIR_ID]["repairs"] is None


def _row(**kw) -> dict:
    base = {
        "ask_id": FIRST_ID,
        "kind": "marker",
        "row_id": "transcript:S1",
        "first_seen": "2026-11-08T12:00:00Z",
        "question": "Merge PR 12?",
        "options": [{"label": "Yes", "description": "push now"}],
    }
    base.update(kw)
    return base


def test_the_relay_body_prints_the_file_the_quality_and_the_repair_lines_in_order():
    body = relay.format_body(
        _row(
            kind="file",
            source_path="/work/holds/hold-1.md",
            quality=["T2", "unannounced"],
            repairs=FIRST_ID,
            duplicate_possible=True,
        )
    )
    lines = body.splitlines()
    assert lines[0] == f"[ASK-RELAY] {FIRST_ID}"
    assert (
        lines[1].startswith("Kind: file") and lines[2] == "File: /work/holds/hold-1.md"
    )
    assert (
        lines[3] == ""
        and lines[4] == "Merge PR 12?"
        and lines[5] == "1. Yes - push now"
    )
    assert lines[6].startswith("Quality: required lines are missing")
    assert "file ask with no chat message that names the file" in lines[6]
    assert lines[7] == f"Repair of: {FIRST_ID}; the earlier ask also remains pending"
    assert lines[8] == "(a copy of this ask may already have been sent)"


def test_a_row_without_the_new_fields_prints_exactly_the_old_body():
    body = relay.format_body(_row())
    assert body == "\n".join(
        [
            f"[ASK-RELAY] {FIRST_ID}",
            "Kind: marker  Handle: transcript:S1  First seen: 2026-11-08T12:00:00Z",
            "",
            "Merge PR 12?",
            "1. Yes - push now",
        ]
    )


def test_the_relay_message_of_a_bare_legacy_marker_prints_the_legacy_quality_only():
    body = relay.format_body(_row(quality=["legacy_marker"], options=[]))
    assert "Quality: legacy marker, no fields" in body.splitlines()
    assert "missing" not in body and "Category" not in body


def test_check_counts_bytes_not_characters():
    text = "é" * (commands.CHECK_MAX_BYTES // 2 + 1)  # under the cap in characters
    result, out = _run_check("stop", text)
    assert result.exit_code == 0 and out["result"] == "unavailable"
