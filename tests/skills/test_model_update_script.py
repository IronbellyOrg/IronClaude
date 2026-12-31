"""run_update.py's own rules, with STAND-IN updaters in throwaway repositories.

This proves ordering, undo, rerun and refusal behaviour. It proves nothing about the
real updaters: that is ``test_model_update_e2e.py``.
"""

from __future__ import annotations

import fcntl
import importlib.util
import json
import shutil
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "src/superclaude/skills/sc-model-update-protocol/scripts/run_update.py"
_spec = importlib.util.spec_from_file_location("run_update", SCRIPT)
tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tool)

ISSUE = "https://github.com/IronbellyOrg/IronClaude/issues/1706"
RELEASE_TEXT = f"the first IronClaude release that includes {ISSUE}"

STUB_IC = """
import json, os, subprocess, sys
from pathlib import Path
a = dict(zip(sys.argv[1::2], sys.argv[2::2]))
repo, out = Path(a["--repo"]), Path(a["--out"])
mode = os.environ.get("STUB_IC", "ready")
if mode not in ("none", "needs_person_only", "tests_failed_only", "crash"):
    target = repo / "src/superclaude/skills/ccsession-tag/ccsession-models.json"
    text = target.read_text()
    for r in json.loads(Path(a["--decisions"]).read_text())["results"]:
        text = text.replace(r["predecessor"], r["upstream_id"])
    target.write_text(text)
owned = ["git", "diff", "--", "src/superclaude/skills/ccsession-tag/ccsession-models.json"]
diff = subprocess.run(owned, cwd=repo, capture_output=True, text=True).stdout
if os.environ.get("STUB_EDIT"):  # someone edits a file while the updater runs
    (repo / os.environ["STUB_EDIT"]).write_text("mine\\n")
if os.environ.get("STUB_LINE"):  # ... or another line of a file the patch changes
    listed = repo / "src/superclaude/skills/ccsession-tag/ccsession-models.json"
    listed.write_text(listed.read_text().replace("line 11", "mine"))
if mode == "crash":  # a traceback: no result, no patch
    sys.exit("ExclusionExhausted: no model available")
if mode == "no_patch":
    sys.exit(1)
if mode == "half_patch":
    (out / "update.patch").write_text(diff[: len(diff) // 2])
    os.kill(os.getpid(), 9)
(out / "update.patch").write_text("" if mode == "empty_patch" else diff)
if mode == "no_result":
    sys.exit(0)
if mode == "bad_result":
    (out / "result.json").write_text("{")
    sys.exit(0)
left = "m-1" in (repo / "docs/a.md").read_text()  # the listed item is still undone
status = "needs_person" if mode.startswith(("needs_person", "tests_")) and left else "ready"
def item(file, required, open_):  # the real updater's row shape
    return {"file": file, "line": 1, "text": "m-1", "why": "w", "required": required, "open": open_}
checklist = [
    item("docs/a.md", True, left and not mode.startswith("tests_failed")),
    item("src/superclaude/skills/ccsession-tag/ccsession-models.json", False, False),  # history
    item("docs/closed.md", True, False),  # already closed
]
word = {"held": "held", "unconfirmed": "unconfirmed", "row_failed": "failed"}.get(mode, "applied")
asked = json.loads(Path(a["--decisions"]).read_text())["results"]
records = [{"candidate_id": r["candidate_id"], "status": word} for r in asked]  # the real shape
if os.environ.get("STUB_ROW"):  # a listed file outside docs/, such as a recorded output
    checklist.append(item(os.environ["STUB_ROW"], True, left))
shape = os.environ.get("STUB_ROWS")
if shape == "empty":
    records = []
if shape == "other":
    records = [{"candidate_id": "gateway-model:someone-else", "status": "applied"}]
if shape == "twice":
    records = records * 2
if shape == "extra":
    records = records + [{"candidate_id": "gateway-model:someone-else", "status": "applied"}]
if shape == "not_rows":
    records = {}
answer = {"schema": "model-update-result/1", "status": status, "records": records, "checklist": checklist}
if shape == "no_records":
    del answer["records"]
if shape == "no_schema":
    del answer["schema"]
(out / "result.json").write_text(json.dumps(answer))
sys.exit(3 if mode == "held" else 0)
"""

STUB_CODER = """
import difflib, json, os, sys
from pathlib import Path
argv = sys.argv[1:]
a = dict(zip(argv[::2], argv[1::2]))
out, folder = Path(a["--out"]), Path(a["--defaults-dir"])
mode = os.environ.get("STUB_CODER", "patched")
old = (folder / "defaults.sh").read_text()
new = old
for r in json.loads(Path(a["--decisions"]).read_text())["results"]:
    new = new.replace(r["predecessor"], r["upstream_id"])
if mode == "killed":
    os.kill(os.getpid(), 9)
if mode == "broken_report":
    (out / "report.json").write_text("{")
    sys.exit(0)
if mode == "refuse":
    report = {"status": "refused", "reasons": [{"code": "paired_order_mismatch"}],
              "ironclaude_handoff": [{"slot": "T1aModel03"}]}
elif mode == "null_reasons":
    report = {"status": "refused", "reasons": None}
elif mode == "missing_patch":
    report = {"status": "patched", "reasons": []}
elif mode == "corrupt_patch":
    (out / "change.patch").write_text("not a patch\\n")
    report = {"status": "patched", "reasons": []}
elif new == old or mode == "none":
    report = {"status": "no_change", "reasons": []}
else:
    name = "templates/VSCode-AIDev02/image/aienv.d/defaults.sh"
    lines = difflib.unified_diff(old.splitlines(True), new.splitlines(True), "a/" + name, "b/" + name)
    (out / "change.patch").write_text("".join(lines))
    report = {"status": "patched", "reasons": []}
(out / "report.json").write_text(json.dumps(report))
sys.exit(2 if mode == "refuse" else 0)
"""


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@localhost", *args],
        cwd=repo,
        check=True,
        capture_output=True,
        text=True,
    ).stdout


def make_repo(root: Path, files: dict[str, str]) -> Path:
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    git(root, "init", "-q", "-b", "master")
    git(root, "add", "-A")
    git(root, "commit", "-qm", "base")
    for name in ("master", "integration"):
        git(root, "update-ref", f"refs/remotes/origin/{name}", "HEAD")
    git(root, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/master")
    git(root, "checkout", "-qb", "me/issue-7")
    return root


def result(name: str, old: str, **changes) -> dict:
    base = {
        "candidate_id": f"gateway-model:{name}",
        "upstream_id": name,
        "predecessor": old,
        "action": "replace",
        "reason": "higher_version",
        "availability": answer(name, name),
        "group": [f"gateway-model:{name}"],
    }
    return {**base, **changes}


def answer(requested: str | None, served: str | None) -> dict:
    return {
        "outcome": "answered",
        "matches_candidate": True,
        "requested_id": requested,
        "served_id": served,
    }


class World:
    def __init__(self, tmp: Path) -> None:
        self.ic = make_repo(
            tmp / "ic",
            {
                tool.IC_UPDATER: STUB_IC,
                tool.LIST: '["m-1", "n-1"]\n',
                tool.ROLES: "[roles]\n\tdevelopment = trunk\n\trelease = master\n",
                "docs/a.md": "m-1\n",
            },
        )
        self.coder = make_repo(
            tmp / "coder",
            {
                tool.CODER_UPDATER: STUB_CODER,
                f"{tool.CODER_DEFAULTS}/defaults.sh": "m-1\nn-1\n",
            },
        )
        self.tmp, self.out = tmp, tmp / "out"
        self.base = tmp / "base.json"
        self.base.write_text("[]")
        self.record = tmp / "record.json"
        self.decide(result("m-2", "m-1"))

    def decide(self, *results: dict) -> None:
        self.record.write_text(
            json.dumps({"schema": tool.SCHEMA, "results": list(results)})
        )

    def args(
        self, *candidates: str, action: str = "run", out: Path | None = None
    ) -> list[str]:
        argv = [action, "--decision", str(self.record), "--coder", str(self.coder)]
        argv += [
            "--ic",
            str(self.ic),
            "--base-models",
            str(self.base),
            "--release",
            RELEASE_TEXT,
        ]
        argv += ["--date", "2026-12-26", "--out", str(out or self.out)]
        for name in candidates or ("m-2",):
            argv += ["--candidate", name]
        return argv

    def files(self) -> tuple[str, str]:
        return (
            (self.ic / tool.LIST).read_text(),
            (self.coder / tool.CODER_DEFAULTS / "defaults.sh").read_text(),
        )

    def untouched(self) -> bool:
        clean = not git(self.ic, "status", "--porcelain") and not git(
            self.coder, "status", "--porcelain"
        )
        return clean and not (self.out / "submit.json").exists()


@pytest.fixture
def world(tmp_path, monkeypatch) -> World:
    monkeypatch.delenv("STUB_IC", raising=False)
    monkeypatch.delenv("STUB_ROWS", raising=False)
    monkeypatch.delenv("STUB_ROW", raising=False)
    monkeypatch.delenv("STUB_CODER", raising=False)
    return World(tmp_path)


def call(capsys, argv: list[str]) -> dict:
    code = tool.main(argv)
    data = json.loads(capsys.readouterr().out)
    assert code == (1 if "refused" in data else 0)
    return data


def submit_all(world: World, capsys, calls: list, fail: str | None = None) -> None:
    """Stand-in for the skill: ask the gate, make the call it names, record the result."""
    while True:
        step = call(capsys, ["next-submit", "--out", str(world.out)])
        if step["done"]:
            return
        calls.append((step["side"], step["checkout"], step["command"]))
        if step["side"] == fail:
            return
        url = f"https://github.com/{step['repo']}/pull/{len(calls)}"
        call(
            capsys,
            [
                "record-submit",
                "--out",
                str(world.out),
                "--side",
                step["side"],
                "--url",
                url,
            ],
        )


def test_both_changes_then_two_monitored_submissions_in_order(world, capsys):
    data = call(capsys, world.args())
    assert [e["side"] for e in data["entries"]] == ["ic", "coder"]
    assert world.files() == ('["m-2", "n-1"]\n', "m-2\nn-1\n")
    calls: list = []
    submit_all(world, capsys, calls)
    assert calls == [
        ("ic", str(world.ic), "/sc:pr-submit --monitor 3"),
        ("coder", str(world.coder), "/sc:pr-submit --monitor 3"),
    ]


def test_a_failed_first_submission_blocks_the_second_and_a_rerun_duplicates_nothing(
    world, capsys
):
    call(capsys, world.args())
    calls: list = []
    submit_all(world, capsys, calls, fail="ic")
    refused = call(
        capsys,
        [
            "record-submit",
            "--out",
            str(world.out),
            "--side",
            "coder",
            "--url",
            "https://github.com/IronbellyOrg/Coder/pull/1",
        ],
    )
    assert refused["refused"] == "out_of_order"
    assert [c[0] for c in calls] == ["ic"]
    calls.clear()
    call(capsys, world.args())
    submit_all(world, capsys, calls)
    submit_all(world, capsys, calls)
    assert [c[0] for c in calls] == ["ic", "coder"]


def test_only_a_fork_pull_request_of_that_repository_is_recorded(world, capsys):
    call(capsys, world.args())
    for url in (
        "https://github.com/SuperClaude-Org/SuperClaude_Framework/pull/1",
        "https://github.com/IronbellyOrg/Coder/pull/1",
    ):
        data = call(
            capsys,
            ["record-submit", "--out", str(world.out), "--side", "ic", "--url", url],
        )
        assert data["refused"] == "bad_url"


def test_a_rerun_keeps_a_persons_edit_and_the_submission_file(
    world, capsys, monkeypatch
):
    monkeypatch.setenv("STUB_IC", "needs_person")
    data = call(capsys, world.args())
    assert data["entries"][0]["person_items"][0]["file"] == "docs/a.md"
    (world.ic / "docs/a.md").write_text("m-2\n")
    before = (world.out / "submit.json").read_bytes()
    call(capsys, world.args())
    assert (world.ic / "docs/a.md").read_text() == "m-2\n"
    assert (world.out / "submit.json").read_bytes() == before


def test_a_run_stopped_after_both_edits_finishes_without_applying_twice(world, capsys):
    call(capsys, world.args())
    changed = world.files()
    (world.out / "submit.json").unlink()
    data = call(capsys, world.args())
    assert [e["side"] for e in data["entries"]] == ["ic", "coder"]
    assert world.files() == changed


@pytest.mark.parametrize("change", ["decision", "branch", "checkout", "reverted"])
def test_a_saved_submission_file_is_not_trusted_for_something_else(
    world, capsys, change
):
    call(capsys, world.args())
    argv = world.args()
    if change == "decision":
        world.decide(result("n-2", "n-1"))
        argv = world.args("n-2")
    if change == "branch":
        git(world.coder, "checkout", "-qb", "me/other")
    if change == "checkout":
        other = shutil.copytree(world.coder, world.tmp / "coder2")
        argv[argv.index("--coder") + 1] = str(other)
    if change == "reverted":
        git(world.coder, "checkout", "-q", "--", ".")
    assert call(capsys, argv)["refused"] == "stale_submit"


def test_a_committed_change_is_still_the_same_submission(world, capsys):
    data = call(capsys, world.args())
    for repo in (world.ic, world.coder):
        git(repo, "commit", "-qam", "update")
    assert call(capsys, world.args()) == data
    assert call(capsys, ["next-submit", "--out", str(world.out)])[
        "check_for_open_pull_request"
    ]


def padded(world: World) -> dict[str, Path]:
    """Give both changed files far-apart lines, so a second edit does not overlap."""
    files = {
        "ic": world.ic / tool.LIST,
        "coder": world.coder / tool.CODER_DEFAULTS / "defaults.sh",
    }
    for side, path in files.items():
        path.write_text(path.read_text() + "".join(f"line {n}\n" for n in range(12)))
        git(getattr(world, side), "commit", "-qam", "pad")
    return files


@pytest.mark.parametrize("side", ["ic", "coder"])
@pytest.mark.parametrize(
    "when, word", [("before_restart", "dirty"), ("after_submit_file", "stale_submit")]
)
def test_another_edit_in_a_changed_file_is_refused_and_kept(
    world, capsys, side, when, word
):
    path = padded(world)[side]
    call(capsys, world.args())
    if when == "before_restart":
        (world.out / "submit.json").unlink()
    path.write_text(path.read_text().replace("line 11", "mine"))
    edited = path.read_bytes()
    assert call(capsys, world.args())["refused"] == word
    assert path.read_bytes() == edited


def test_an_edit_in_a_changed_file_during_the_update_is_kept_not_submitted(
    world, capsys, monkeypatch
):
    path = padded(world)["ic"]
    before = path.read_text()
    monkeypatch.setenv("STUB_LINE", "1")
    assert call(capsys, world.args())["refused"] == "undo_incomplete"
    assert path.read_text() == before.replace("line 11", "mine")
    assert not (world.out / "submit.json").exists()


def test_an_open_item_does_not_excuse_edits_in_other_changed_files(
    world, capsys, monkeypatch
):
    monkeypatch.setenv("STUB_IC", "needs_person")
    path = padded(world)["ic"]
    data = call(capsys, world.args())
    (world.ic / "docs/a.md").write_text("m-2\n")  # the listed item itself
    assert call(capsys, world.args()) == data
    path.write_text(path.read_text().replace("line 11", "mine"))
    assert call(capsys, world.args())["refused"] == "stale_submit"


def test_a_failed_comparison_never_counts_as_clean(world, capsys, monkeypatch):
    path = padded(world)["ic"]
    call(capsys, world.args())
    path.write_text(path.read_text().replace("line 11", "mine"))
    real = tool.subprocess.run

    def broken(argv, **options):
        if argv[1] == "diff":
            return subprocess.CompletedProcess(argv, 128, "", "")
        return real(argv, **options)

    monkeypatch.setattr(tool.subprocess, "run", broken)
    assert call(capsys, world.args())["refused"] == "git"


def test_a_branch_switch_on_the_side_with_nothing_to_submit_is_stale(
    world, capsys, monkeypatch
):
    monkeypatch.setenv("STUB_IC", "none")
    assert [e["side"] for e in call(capsys, world.args())["entries"]] == ["coder"]
    git(world.ic, "checkout", "-qb", "me/other")
    assert call(capsys, world.args())["refused"] == "stale_submit"


PRIVATE = "https://catalog.internal.example"
BAD_LINKS = [
    f"{PRIVATE}/models",
    "catalog.internal.example/models",
    f"{ISSUE} {PRIVATE}",  # an allowed link with text after it
    f"{ISSUE}>,<{PRIVATE}",
    "https://github.com/IronbellyOrg/../elsewhere",
]


@pytest.mark.parametrize(
    "option, value",
    [(option, v) for option in ("--link", "--reorder-source") for v in BAD_LINKS]
    + [
        ("--release", f"see {PRIVATE}"),
        ("--release", f"{RELEASE_TEXT} {PRIVATE}"),
        ("--release", f"{tool.RELEASE}catalog.internal.example/models"),
        ("--release", f"{tool.RELEASE}m-2 catalog.internal.example"),
    ],
)
def test_a_link_outside_the_organisation_is_refused(world, capsys, option, value):
    argv = world.args() + [option, value]
    assert call(capsys, argv)["refused"] == "private_link"
    assert world.untouched() and not world.out.exists()


@pytest.mark.parametrize(
    "extra",
    [
        ["--link", ISSUE, "--reorder-source", f"{ISSUE}#issuecomment-1"],
        ["--release", f"{tool.RELEASE}m-2"],  # the form for a manual update
    ],
)
def test_an_organisation_link_or_the_model_ids_are_accepted(world, capsys, extra):
    assert call(capsys, world.args() + extra)["status"] == "ready_to_test"


@pytest.mark.parametrize("items", [True, False])
def test_an_empty_ironclaude_patch_never_lets_coder_go_first_unnoticed(
    world, capsys, monkeypatch, items
):
    monkeypatch.setenv("STUB_IC", "needs_person_only" if items else "none")
    data = call(capsys, world.args())
    step = call(capsys, ["next-submit", "--out", str(world.out)])
    if items:  # IronClaude still has work: it stays first, and nothing is submitted
        first = data["entries"][0]
        assert first["side"] == "ic" and first["person_items"] and first["files"] == []
        assert step["refused"] == "items_open"
    else:
        assert [e["side"] for e in data["entries"]] == ["coder"]
        assert step["requires_released_ironclaude"]
    assert call(capsys, world.args()) == data


@pytest.mark.parametrize(
    "mode, edited",
    [
        ("no_patch", None),
        ("no_patch", "docs/a.md"),
        ("half_patch", None),
        ("half_patch", "docs/a.md"),
        ("empty_patch", None),
        ("ready", "docs/a.md"),  # a good patch, and a person's edit beside it
    ],
)
def test_a_change_no_patch_accounts_for_is_left_in_place(
    world, capsys, monkeypatch, mode, edited
):
    listed_before = world.files()[0]
    monkeypatch.setenv("STUB_IC", mode)
    if edited:
        monkeypatch.setenv("STUB_EDIT", edited)
    assert call(capsys, world.args())["refused"] == "undo_incomplete"
    listed, coder = world.files()
    # The updater's recorded change is reversed; anything without a patch stays.
    assert listed == (listed_before if mode == "ready" else '["m-2", "n-1"]\n')
    assert coder == "m-1\nn-1\n" and (world.out / "binding.json").is_file()
    assert not (world.out / "submit.json").exists()
    if edited:
        assert (world.ic / edited).read_text() == "mine\n"


def test_an_open_item_blocks_submission_until_the_updater_says_ready(
    world, capsys, monkeypatch
):
    """Rehearsal: open, refused, resolved, then allowed, IronClaude first."""
    monkeypatch.setenv("STUB_IC", "needs_person")
    call(capsys, world.args())
    out = ["--out", str(world.out)]
    url = "https://github.com/IronbellyOrg/IronClaude/pull/1"
    early = ["record-submit", *out, "--side", "ic", "--url", url]
    assert call(capsys, ["next-submit", *out])["refused"] == "items_open"
    assert call(capsys, early)["refused"] == "items_open"
    assert call(capsys, ["recheck", *out])["refused"] == "items_open"  # still undone
    (world.ic / "docs/a.md").write_text("m-2\n")
    assert call(capsys, ["next-submit", *out])["refused"] == "items_open"  # unchecked
    assert call(capsys, ["recheck", *out])["status"] == "verified"
    assert (world.ic / "docs/a.md").read_text() == "m-2\n"
    calls: list = []
    submit_all(world, capsys, calls)
    assert [c[0] for c in calls] == ["ic", "coder"]


def test_only_open_required_rows_are_work_and_history_excuses_no_edit(
    world, capsys, monkeypatch
):
    path = padded(world)["ic"]  # also the file the history row names
    monkeypatch.setenv("STUB_IC", "needs_person")
    data = call(capsys, world.args())
    listed = [row["file"] for row in data["entries"][0]["person_items"]]
    assert listed == ["docs/a.md"]
    path.write_text(path.read_text().replace("line 11", "mine"))
    assert call(capsys, world.args())["refused"] == "stale_submit"


@pytest.mark.parametrize("mode", ["tests_failed", "tests_failed_only"])
def test_a_request_for_a_person_with_no_open_row_still_blocks_submission(
    world, capsys, monkeypatch, mode
):
    monkeypatch.setenv("STUB_IC", mode)
    data = call(capsys, world.args())
    first = data["entries"][0]
    assert first["side"] == "ic" and first["needs_recheck"]
    assert first["person_items"] == []
    assert call(capsys, world.args()) == data
    out = ["--out", str(world.out)]
    assert call(capsys, ["next-submit", *out])["refused"] == "items_open"
    original = (world.ic / "docs/a.md").read_bytes()
    (world.ic / "docs/a.md").write_text("m-2\n")  # a fix in a file nobody listed
    assert call(capsys, ["recheck", *out])["refused"] == "unowned_changes"
    (world.ic / "docs/a.md").write_bytes(original)
    monkeypatch.setenv("STUB_IC", "none")  # ready: the cause was outside the checkout
    assert call(capsys, ["recheck", *out])["status"] == "verified"
    assert call(capsys, ["next-submit", *out])["side"] == "ic"


@pytest.mark.parametrize(
    "mode, word",
    [
        ("bad_result", "ic_failed"),  # unreadable answer
        ("no_result", "items_open"),  # the old answer stays: still not ready
        ("held", "items_open"),
    ],
)
def test_a_recheck_that_is_not_clearly_ready_keeps_submission_blocked(
    world, capsys, monkeypatch, mode, word
):
    monkeypatch.setenv("STUB_IC", "needs_person")
    call(capsys, world.args())
    (world.ic / "docs/a.md").write_text("m-2\n")
    monkeypatch.setenv("STUB_IC", mode)
    out = ["--out", str(world.out)]
    assert call(capsys, ["recheck", *out])["refused"] == word
    assert call(capsys, ["next-submit", *out])["refused"] == "items_open"


def test_a_recheck_that_changes_the_checkout_is_refused(world, capsys, monkeypatch):
    monkeypatch.setenv("STUB_IC", "needs_person")
    call(capsys, world.args())
    (world.ic / "docs/a.md").write_text("m-2\n")
    monkeypatch.setenv("STUB_EDIT", "docs/b.md")
    out = ["--out", str(world.out)]
    assert call(capsys, ["recheck", *out])["refused"] == "recheck_changed"
    assert call(capsys, ["next-submit", *out])["refused"] == "items_open"


@pytest.mark.parametrize(
    "change, next_word, again",
    [
        ("item_file", "items_open", "items_open"),  # the item is undone again
        ("decision", None, "stale_submit"),
        ("command", None, "stale_command"),
    ],
)
def test_an_earlier_ready_answer_is_never_reused_after_a_change(
    world, capsys, monkeypatch, change, next_word, again
):
    monkeypatch.setenv("STUB_IC", "needs_person")
    call(capsys, world.args())
    (world.ic / "docs/a.md").write_text("m-2\n")
    out = ["--out", str(world.out)]
    assert call(capsys, ["recheck", *out])["status"] == "verified"
    if change == "item_file":
        (world.ic / "docs/a.md").write_text("m-1 again\n")
    if change == "decision":
        saved = json.loads((world.out / "record.json").read_text())
        saved["results"][0]["reason"] = "another"
        (world.out / "record.json").write_text(json.dumps(saved))
    if change == "command":
        path = world.out / "ic-command.json"
        saved = json.loads(path.read_text())
        saved["argv"][saved["argv"].index("--repo") + 1] = str(world.coder)
        path.write_text(json.dumps(saved))
    if next_word:  # the gate notices a changed file by itself
        assert call(capsys, ["next-submit", *out])["refused"] == next_word
    assert call(capsys, ["recheck", *out])["refused"] == again
    assert call(capsys, ["next-submit", *out])["refused"] == "items_open"


@pytest.mark.parametrize("mode", ["unconfirmed", "row_failed"])
def test_a_record_that_is_not_a_finished_edit_is_never_submitted(
    world, capsys, monkeypatch, mode
):
    before = world.files()
    monkeypatch.setenv("STUB_IC", mode)  # exit 0, yet the edit is not finished
    assert call(capsys, world.args())["refused"] == "ic_held"
    assert world.files() == before and not (world.out / "submit.json").exists()
    assert list((world.out / "ic").glob("result*.json"))  # the evidence stays


BAD_ROWS = ["empty", "other", "twice", "extra", "not_rows", "no_records", "no_schema"]


@pytest.mark.parametrize("shape", BAD_ROWS)
def test_a_result_that_is_not_exactly_the_selection_is_refused_and_undone(
    world, capsys, monkeypatch, shape
):
    before = world.files()
    monkeypatch.setenv("STUB_ROWS", shape)  # status ready, exit 0
    assert call(capsys, world.args())["refused"] == "ic_held"
    assert world.files() == before and not (world.out / "submit.json").exists()


@pytest.mark.parametrize("shape", BAD_ROWS)
def test_a_recheck_of_another_selection_verifies_nothing(
    world, capsys, monkeypatch, shape
):
    monkeypatch.setenv("STUB_IC", "needs_person")
    call(capsys, world.args())
    (world.ic / "docs/a.md").write_text("m-2\n")
    out = ["--out", str(world.out)]
    assert call(capsys, ["recheck", *out])["status"] == "verified"
    monkeypatch.setenv("STUB_ROWS", shape)
    assert call(capsys, ["recheck", *out])["refused"] == "items_open"
    assert call(capsys, ["next-submit", *out])["refused"] == "items_open"


def test_a_listed_recorded_output_is_kept_and_no_other_fixture(
    world, capsys, monkeypatch
):
    listed, other = "tests/fixtures/resolutions.json", "tests/fixtures/other.json"
    for name in (listed, other):
        (world.ic / name).parent.mkdir(parents=True, exist_ok=True)
        (world.ic / name).write_text("old\n")
    git(world.ic, "add", "-A")
    git(world.ic, "commit", "-qm", "recorded outputs")
    monkeypatch.setenv("STUB_IC", "needs_person")
    monkeypatch.setenv("STUB_ROW", listed)
    data = call(capsys, world.args())
    assert listed in [row["file"] for row in data["entries"][0]["person_items"]]
    (world.ic / "docs/a.md").write_text("m-2\n")
    (world.ic / listed).write_text("new\n")
    out = ["--out", str(world.out)]
    (world.ic / other).write_text("new\n")
    refused = call(capsys, ["recheck", *out])
    assert refused["refused"] == "unowned_changes" and other in refused["detail"]
    assert call(capsys, ["next-submit", *out])["refused"] == "items_open"
    (world.ic / other).write_text("old\n")
    assert call(capsys, ["recheck", *out])["status"] == "verified"
    saved = json.loads((world.out / "submit.json").read_text())["entries"][0]
    assert listed in saved["items_verified"] and other not in saved["items_verified"]
    assert call(capsys, ["next-submit", *out])["side"] == "ic"


def test_an_updater_crash_keeps_what_it_said(world, capsys, monkeypatch):
    before = world.files()
    monkeypatch.setenv("STUB_IC", "crash")
    refused = call(capsys, world.args())
    said = world.out / "ic" / "updater.err"
    assert str(said) in refused["detail"], refused
    assert "ExclusionExhausted: no model available" in said.read_text()
    assert not (world.out / "ic" / "result.json").exists()
    assert not (world.out / "submit.json").exists() and world.files()[1] == before[1]


def test_a_recheck_that_writes_no_new_result_never_reuses_the_ready_one(
    world, capsys, monkeypatch
):
    monkeypatch.setenv("STUB_IC", "needs_person")
    call(capsys, world.args())
    (world.ic / "docs/a.md").write_text("m-2\n")
    out = ["--out", str(world.out)]
    assert call(capsys, ["recheck", *out])["status"] == "verified"
    ready = (world.out / "ic" / "result.json").read_bytes()
    (world.ic / "docs/a.md").write_text("m-2 again\n")  # a listed file changes
    monkeypatch.setenv("STUB_IC", "no_result")  # exit 0, nothing written
    refused = call(capsys, ["recheck", *out])
    assert refused["refused"] == "items_open" and "no new result" in refused["detail"]
    assert call(capsys, ["next-submit", *out])["refused"] == "items_open"
    assert (world.out / "ic" / "result.json").read_bytes() == ready  # still resumable


def test_a_refusal_never_points_at_an_absent_or_earlier_error_file(
    world, capsys, monkeypatch
):
    monkeypatch.setenv("STUB_IC", "crash")
    call(capsys, world.args())
    assert (world.out / "ic" / "updater.err").is_file()
    monkeypatch.setenv("STUB_IC", "no_result")  # exit 0, no result, nothing said
    detail = call(capsys, world.args())["detail"]
    assert "updater.err" not in detail
    assert not (world.out / "ic" / "updater.err").exists()
    assert (world.out / "ic" / "updater.undone-1.err").is_file()


def test_earlier_updater_results_are_kept(world, capsys, monkeypatch):
    monkeypatch.setenv("STUB_IC", "held")
    assert call(capsys, world.args())["refused"] == "ic_held"
    held = (world.out / "ic" / "result.json").read_bytes()
    monkeypatch.setenv("STUB_IC", "needs_person")
    call(capsys, world.args())
    assert (world.out / "ic" / "result.undone-1.json").read_bytes() == held
    asked = (world.out / "ic" / "result.json").read_bytes()
    (world.ic / "docs/a.md").write_text("m-2\n")
    assert call(capsys, ["recheck", "--out", str(world.out)])["status"] == "verified"
    assert (world.out / "ic" / "result.undone-2.json").read_bytes() == asked


def test_only_the_named_candidates_are_applied(world, capsys):
    world.decide(result("m-2", "m-1"), result("n-2", "n-1"))
    call(capsys, world.args("m-2"))
    assert world.files() == ('["m-2", "n-1"]\n', "m-2\nn-1\n")


@pytest.mark.parametrize(
    "results, word",
    [
        ([result("m-2", "m-1", action="held", reason="no_scores")], "held"),
        ([result("m-2", "m-1", availability={"outcome": "substituted"})], "unverified"),
        ([result("n-2", "n-1")], "unknown_candidate"),
    ],
)
def test_an_unsafe_record_changes_nothing(world, capsys, results, word):
    world.decide(*results)
    assert call(capsys, world.args("m-2"))["refused"] == word
    assert world.untouched()


@pytest.mark.parametrize(
    "upstream, requested, served",
    [
        ("m-2", "m-2", "other"),
        ("other", "other", "m-2"),
        ("other", "m-2", "m-2"),
        ("m-2", "other", "m-2"),
        ("m-2", "m-2", None),
        ("m-2", None, "m-2"),
        ("m-2", "m-2", ""),
    ],
)
def test_every_id_must_be_the_candidate_itself(
    world, capsys, upstream, requested, served
):
    world.decide(
        result(
            "m-2",
            "m-1",
            upstream_id=upstream,
            availability=answer(requested, served),
        )
    )
    assert call(capsys, world.args("m-2"))["refused"] == "unverified"
    assert world.untouched()


@pytest.mark.parametrize("stopped", ["after_ironclaude", "after_both"])
def test_an_interrupted_update_cannot_be_continued_as_another_one(
    world, capsys, monkeypatch, stopped
):
    if stopped == "after_ironclaude":

        def interrupted(*args):
            raise KeyboardInterrupt

        monkeypatch.setattr(tool, "_coder", interrupted)
        with pytest.raises(KeyboardInterrupt):
            tool.main(world.args())
        monkeypatch.undo()
    else:
        call(capsys, world.args())
        (world.out / "submit.json").unlink()

    def state():
        kept = sorted(p for p in world.out.rglob("*") if p.is_file())
        return world.files(), [(p.name, p.read_bytes()) for p in kept]

    before = state()
    world.decide(result("m-2", "m-1"), result("n-2", "n-1"))
    assert call(capsys, world.args("n-2"))["refused"] == "stale_submit"
    assert state() == before
    assert call(capsys, world.args("m-2"))["status"] == "ready_to_test"
    assert world.files() == ('["m-2", "n-1"]\n', "m-2\nn-1\n")


def test_one_held_result_stops_the_good_one(world, capsys):
    world.decide(result("m-2", "m-1"), result("n-2", "n-1", action="held"))
    assert call(capsys, world.args("m-2", "n-2"))["refused"] == "held"
    assert world.untouched()


@pytest.mark.parametrize(
    "side, name",
    [("ic", "trunk"), ("ic", "master"), ("coder", "master"), ("coder", "")],
)
def test_a_role_default_or_detached_checkout_is_refused(world, capsys, side, name):
    """``trunk`` is protected only because the IronClaude roles file says so."""
    repo = getattr(world, side)
    git(repo, "checkout", "-q", *(("-B", name) if name else ("--detach",)))
    assert call(capsys, world.args())["refused"] == "branch"
    assert world.untouched()


def test_uncommitted_work_is_refused_and_kept(world, capsys):
    (world.ic / "docs/a.md").write_text("half finished\n")
    assert call(capsys, world.args())["refused"] == "dirty"
    assert (world.ic / "docs/a.md").read_text() == "half finished\n"


@pytest.mark.parametrize(
    "name, value, word",
    [
        ("STUB_IC", "held", "ic_held"),
        ("STUB_CODER", "refuse", "coder_refused"),
        ("STUB_CODER", "broken_report", "coder_failed"),
        ("STUB_CODER", "null_reasons", "update_failed"),
        ("STUB_CODER", "missing_patch", "update_failed"),
        ("STUB_CODER", "corrupt_patch", "git"),
        ("STUB_CODER", "killed", "coder_refused"),
    ],
)
def test_an_updater_refusal_leaves_both_copies_as_they_were(
    world, capsys, monkeypatch, name, value, word
):
    monkeypatch.setenv(name, value)
    assert call(capsys, world.args())["refused"] == word
    assert world.untouched()
    monkeypatch.delenv(name)
    assert call(capsys, world.args())["status"] == "ready_to_test"


def restored(world: World) -> bool:
    """Both copies are as before, apart from a ``.dev/`` note a person had."""
    changed = git(world.ic, "status", "--porcelain", "--", ".", ":(exclude).dev")
    changed += git(world.coder, "status", "--porcelain")
    return not changed and not (world.out / "submit.json").exists()


@pytest.mark.parametrize(
    "mode, word", [("bad_result", "ic_failed"), ("no_result", "ic_held")]
)
def test_an_unreadable_or_missing_result_restores_both(
    world, capsys, monkeypatch, mode, word
):
    note = world.ic / ".dev/note.md"
    note.parent.mkdir()
    note.write_text("keep\n")
    monkeypatch.setenv("STUB_IC", mode)
    assert call(capsys, world.args())["refused"] == word
    assert restored(world) and note.read_text() == "keep\n"
    monkeypatch.delenv("STUB_IC")
    assert call(capsys, world.args())["status"] == "ready_to_test"


@pytest.mark.parametrize("mode", ["bad_result", "no_result"])
@pytest.mark.parametrize("case", ["unrelated_edit", "line_edited", "reverse_fails"])
def test_what_cannot_be_undone_is_left_and_the_patch_kept(
    world, capsys, monkeypatch, mode, case
):
    before = world.files()
    monkeypatch.setenv("STUB_IC", mode)
    edited = {"unrelated_edit": "docs/a.md", "line_edited": tool.LIST}.get(case)
    if edited:
        monkeypatch.setenv("STUB_EDIT", edited)
    else:
        real = tool._run

        def failing(argv, *rest):
            if argv[:3] == ["git", "apply", "--reverse"] and "--check" not in argv:
                return subprocess.CompletedProcess(argv, 1, "", "")
            return real(argv, *rest)

        monkeypatch.setattr(tool, "_run", failing)
    assert call(capsys, world.args())["refused"] == "undo_incomplete"
    listed, coder = world.files()
    assert coder == before[1] and (world.out / "ic.patch").is_file()
    assert not (world.out / "submit.json").exists()
    if case == "unrelated_edit":
        assert listed == before[0]  # the update is reversed, the edit is not
        assert (world.ic / "docs/a.md").read_text() == "mine\n"
    else:
        assert listed == ("mine\n" if case == "line_edited" else '["m-2", "n-1"]\n')


def test_a_run_interrupted_after_the_updater_is_resumed_without_running_it_again(
    world, capsys, monkeypatch
):
    real = tool._run

    def interrupted(argv, *rest):
        done = real(argv, *rest)
        if argv[1].endswith("update_models.py"):
            raise KeyboardInterrupt
        return done

    def never_again(argv, *rest):
        assert not argv[1].endswith("update_models.py")
        return real(argv, *rest)

    monkeypatch.setattr(tool, "_run", interrupted)
    with pytest.raises(KeyboardInterrupt):
        tool.main(world.args())
    assert (world.out / "ic.patch").is_file()
    monkeypatch.setattr(tool, "_run", never_again)
    assert call(capsys, world.args())["status"] == "ready_to_test"


def test_no_change_writes_no_submission(world, capsys, monkeypatch):
    monkeypatch.setenv("STUB_IC", "none")
    monkeypatch.setenv("STUB_CODER", "none")
    assert call(capsys, world.args())["status"] == "no_change"
    assert world.untouched()


def test_an_overlapping_run_on_the_same_checkouts_is_refused(world, capsys):
    with (world.ic / ".git/model-update.lock").open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        assert call(capsys, world.args(out=world.tmp / "other"))["refused"] == "busy"
    assert world.untouched()


def test_the_output_folder_must_be_outside_the_checkouts(world, capsys):
    assert (
        call(capsys, world.args(out=world.ic / "out"))["refused"]
        == "out_inside_checkout"
    )


def test_new_slots_reads_the_handoff_and_changes_nothing(world, capsys, monkeypatch):
    monkeypatch.setenv("STUB_CODER", "refuse")
    data = call(capsys, world.args(action="new-slots"))
    assert data["ironclaude_handoff"] == [{"slot": "T1aModel03"}]
    assert world.untouched()


@pytest.mark.parametrize("action", ["run", "new-slots"])
@pytest.mark.parametrize(
    "group",
    [
        None,  # missing
        "gateway-model:m-2",  # not a list
        ["gateway-model:m-2", "gateway-model:$(id)"],
        ["gateway-model:n-2"],  # without its own id
        ["gateway-model:m-2", "gateway-model:x-9"],  # not selected
        ["gateway-model:m-2", "gateway-model:n-2"],  # n-2 does not agree
    ],
    ids=["missing", "text", "shape", "not-own", "unnamed", "differs"],
)
def test_a_group_that_is_not_wholly_named_stops_before_any_updater(
    world, capsys, action, group
):
    world.decide(result("m-2", "m-1", group=group), result("n-2", "n-1"))
    step = call(capsys, world.args("m-2", "n-2", action=action))
    assert step["refused"] == "bad_group"
    assert world.untouched() and [p.name for p in world.out.iterdir()] == [".lock"]


@pytest.mark.parametrize("action", ["run", "new-slots"])
def test_a_candidate_id_outside_the_pattern_is_refused(world, capsys, action):
    step = call(capsys, world.args("m-2;id", action=action))
    assert step["refused"] == "bad_candidate"
    assert world.untouched() and [p.name for p in world.out.iterdir()] == [".lock"]


CODER_ISSUE = "https://github.com/IronbellyOrg/Coder/issues/12"
SIBLING_LINE = f"- Sibling issue: {CODER_ISSUE}"
HEADING = "## Acceptance criteria (model pair)"


def marker(model: str, side: str = "ic") -> str:
    name = f"gateway-model:{model}"
    return f"<!-- sc:model-pair v1 side={side} candidate={name} -->"


def final_body(*models: str, described: tuple | None = None) -> str:
    """The filed shape: the description's markers, one blank line, then the block."""
    first = [marker(m) for m in (models if described is None else described)]
    block = [marker(m) for m in models]
    lines = ["Split from a parent", "", *first, "", *block, HEADING, ""]
    return "\n".join([*lines, SIBLING_LINE, ""])


def read_markers(tmp_path: Path, capsys, body: str) -> dict:
    saved = tmp_path / "issue.json"
    saved.write_text(json.dumps({"body": body}))
    return call(capsys, ["markers", "--issue-json", str(saved)])


@pytest.mark.parametrize(
    "body",
    [
        final_body("m-2", "n-2"),  # each marker twice
        final_body("m-2", "n-2", described=()),  # each marker once
        final_body("m-2", "n-2", described=("m-2",)),
        final_body("m-2", "n-2").replace("\n", "\r\n"),
    ],
    ids=["twice", "once", "partly-described", "crlf"],
)
def test_markers_prints_each_id_once_and_the_coder_link(tmp_path, capsys, body):
    assert read_markers(tmp_path, capsys, body) == {
        "candidates": ["gateway-model:m-2", "gateway-model:n-2"],
        "sibling": CODER_ISSUE,
    }


GOOD = final_body("m-2")


@pytest.mark.parametrize(
    "body, word",
    [
        (final_body("m-2$(id)"), "bad_marker"),
        (final_body("m-2`id`"), "bad_marker"),
        (final_body("m..2"), "bad_marker"),
        (GOOD.replace("gateway-model:", "other-model:"), "bad_marker"),
        (GOOD + "<!-- sc:model-pair v2 candidate=m-2 -->\n", "bad_marker"),
        (GOOD + marker("m-2", "coder") + "\n", "bad_marker"),
        (final_body("m-2", described=("m-2", "n-2")), "conflicting_markers"),
        (GOOD + marker("n-2") + "\n", "conflicting_markers"),
        (GOOD + HEADING + "\n", "conflicting_markers"),
        (GOOD.replace(HEADING, "\n" + HEADING), "conflicting_markers"),
        (SIBLING_LINE + "\n", "no_marker"),
        (GOOD.replace(SIBLING_LINE, ""), "bad_sibling"),
        (GOOD + SIBLING_LINE + "\n", "bad_sibling"),
        (GOOD.replace("/Coder/", "/IronClaude/"), "bad_sibling"),
        (GOOD.replace("/issues/12", "/issues/12;id"), "bad_sibling"),
    ],
    ids=[
        "substitution",
        "backtick",
        "dots",
        "prefix",
        "malformed-beside-valid",
        "coder-side",
        "extra-in-description",
        "extra-elsewhere",
        "two-headings",
        "empty-block",
        "no-marker",
        "no-sibling",
        "two-siblings",
        "not-coder",
        "sibling-suffix",
    ],
)
def test_markers_refuses_the_whole_body_and_prints_none_of_it(
    tmp_path, capsys, body, word
):
    step = read_markers(tmp_path, capsys, body)
    assert set(step) == {"refused", "detail"} and step["refused"] == word, step
    assert not any(part in step["detail"] for part in ("m-2", "n-2", "http", "$("))


def test_markers_refuses_a_file_it_cannot_read(tmp_path, capsys):
    step = call(capsys, ["markers", "--issue-json", str(tmp_path / "absent.json")])
    assert step["refused"] == "bad_issue"


def test_the_released_list_comes_from_origin_master_not_the_working_copy(world, capsys):
    (world.ic / tool.LIST).write_text("edited\n")
    target = world.tmp / "released.json"
    call(capsys, ["base-models", "--ic", str(world.ic), "--out", str(target)])
    assert target.read_text() == '["m-1", "n-1"]\n'
