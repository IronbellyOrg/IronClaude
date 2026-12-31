"""The model update with the REAL helpers on disposable copies. No network, push or model call.

Each case skips, and names the missing part, when its helper is not available. A skip is
not a pass. ``MODEL_UPDATE_CODER_CHECKOUT`` names a Coder checkout; it is only read, and
it is withheld from the updaters this file starts.

Records are built for whatever model lists the checkout holds, and the old model data of
the history cases is pinned under ``fixtures/model_update/``, so the file does not have to
change when the lists do. The history cases replay old DATA on today's application; they
are not exact old checkouts. Open updater items must hold submission back: a case that
ends there proves the block, not a submission.
"""

from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import os
import re
import runpy
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from tests.review.test_review_manifest import RECORDED_SHADOW_RUNS
from tests.skills.test_model_update_script import (
    RELEASE_TEXT,
    call,
    git,
    make_repo,
    tool,
)

REPO = Path(__file__).resolve().parents[2]
CODER_SETTING = "MODEL_UPDATE_CODER_CHECKOUT"
CODER = Path(os.environ.get(CODER_SETTING, "/nonexistent"))
FIXTURES = CODER / ".github/contract-tests/fixtures/central-defaults-update"
IC_UPDATER = REPO / tool.IC_UPDATER
GLM_ROUTING = "src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py"
MODELS_PY = "src/superclaude/skills/ccsession-tag/models.py"
TIER_PAGE = "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md"

SCORING_PART = "superclaude.cli.model_policy"  # issue 1704
NO_SCORING = "model-policy decide (issue 1704) is absent"
NO_UPDATER = "IronClaude updater (issue 1707) is absent"


def absent(module: str) -> bool:
    """True when ``module`` is not installed.

    It is looked up, not imported under ``except``: a part that is installed but
    broken must still raise.
    """
    try:
        return importlib.util.find_spec(module) is None
    except ModuleNotFoundError as error:
        if f"{module}.".startswith(f"{error.name}."):  # a parent of it is missing
            return True
        raise


scoring = None
if not absent(SCORING_PART):  # the scoring part's own tests and their fake network
    from tests.cli.model_policy import test_commands as scoring

    network = scoring.network

needs_coder = pytest.mark.skipif(
    not (CODER / tool.CODER_UPDATER).is_file(),
    reason="Coder updater: set MODEL_UPDATE_CODER_CHECKOUT",
)
needs_scoring = pytest.mark.skipif(scoring is None, reason=NO_SCORING)
needs_ic = pytest.mark.usefixtures("ic_can_apply")  # judged by what it does


# The updater runs the tests that name a replaced model, this file among them. A nested
# run that saw the Coder checkout would start the updater again, without end, so the
# setting is withheld from the updater's children only. This run keeps it.
def updater_environment() -> dict:
    return {k: v for k, v in os.environ.items() if k != CODER_SETTING}


def update(capsys, argv: list) -> dict:
    """``call`` for a command that starts an updater."""
    with pytest.MonkeyPatch.context() as patch:
        patch.delenv(CODER_SETTING, raising=False)
        return call(capsys, argv)


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def test_an_update_call_hides_the_coder_checkout_from_its_children(monkeypatch, capsys):
    """The updater's child gets no Coder checkout; this process keeps its own."""
    child = f"import os; print(os.environ.get('{CODER_SETTING}'))"
    seen = []

    def spy(_capsys, _argv):
        done = subprocess.run([sys.executable, "-c", child], capture_output=True)
        seen.append(done.stdout.strip())
        return {}

    monkeypatch.setenv(CODER_SETTING, "/some/coder")
    monkeypatch.setitem(globals(), "call", spy)
    update(capsys, [])
    assert seen == [b"None"]
    assert os.environ[CODER_SETTING] == "/some/coder"


# --- replays, Coder side only -----------------------------------------------------


@needs_coder
@pytest.mark.parametrize(
    "pr, date, extra",
    [
        (
            "693",
            "2026-12-17",
            ["--reorder-source", "https://example.invalid/owner-order"],
        ),
        ("758", "2026-12-22", []),
    ],
    ids=["astra-coder-only", "opus-sonnet-coder-only"],
)
def test_replay_coder_updater_alone(tmp_path, pr, date, extra):
    before = FIXTURES / pr / "before"
    text = (before / "defaults.sh").read_bytes()
    tree = make_repo(
        tmp_path / "coder",
        {
            f"{tool.CODER_DEFAULTS}/VERSION": (before / "VERSION").read_text(),
            f"{tool.CODER_DEFAULTS}/CHANGELOG.md": (
                FIXTURES / "CHANGELOG.md"
            ).read_text(),
            f"{tool.CODER_DEFAULTS}/defaults.sha256": f"{hashlib.sha256(text).hexdigest()}  defaults.sh\n",
            f"{tool.CODER_DEFAULTS}/defaults.sh": text.decode(),
        },
    )
    out = tmp_path / "out"
    argv = [sys.executable, str(CODER / tool.CODER_UPDATER)]
    argv += ["--decisions", str(FIXTURES / pr / "decisions.json")]
    argv += ["--defaults-dir", str(tree / tool.CODER_DEFAULTS)]
    argv += ["--base-models", str(FIXTURES / "base-models.json")]
    argv += ["--paired-models", str(FIXTURES / "paired-models.json")]
    argv += [
        "--ironclaude-release",
        "synthetic",
        "--date",
        date,
        "--out",
        str(out),
        *extra,
    ]
    done = subprocess.run(argv, capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr
    assert load(out / "report.json")["status"] == "patched"
    git(tree, "apply", str(out / "change.patch"))
    assert (tree / tool.CODER_DEFAULTS / "defaults.sh").read_bytes() == (
        FIXTURES / pr / "after" / "defaults.sh"
    ).read_bytes()


# --- held results from real decision records --------------------------------------


def decide(tmp_path: Path, names: list[str]) -> dict:
    done = scoring.run(tmp_path, names)
    assert done.exit_code == 0, done.output
    return load(tmp_path / "out.json")


@needs_scoring
@pytest.mark.parametrize(
    "case",
    ["absent_scores", "unreadable_page", "unavailable", "substituted", "one_held"],
)
def test_a_held_decision_stops_before_any_edit(
    tmp_path, network, monkeypatch, capsys, case
):
    name = "ex-nova-1"
    if case == "absent_scores":
        monkeypatch.setitem(scoring.SCORES, name, None)
    if case == "unavailable":
        network.status[name] = 404
    if case == "substituted":
        real = scoring.Network.__call__

        def other(self, request):
            if request.method == "POST":
                return scoring.httpx.Response(200, json={"model": "ex-sonnet-5.5"})
            return real(self, request)

        monkeypatch.setattr(scoring.Network, "__call__", other)
    names = ["ex-opus-5.6", name] if case == "one_held" else [name]
    record = decide(tmp_path, names)
    held = [r for r in record["results"] if r["upstream_id"] == name]
    assert held[0]["action"] in ("held", "retry"), held[0]

    ic = make_repo(tmp_path / "ic", {"keep": "x\n"})
    coder = make_repo(tmp_path / "coder", {"keep": "x\n"})
    argv = [
        "run",
        "--decision",
        str(tmp_path / "out.json"),
        "--ic",
        str(ic),
        "--coder",
        str(coder),
    ]
    argv += [
        "--base-models",
        str(tmp_path / "tiers.md"),
        "--release",
        RELEASE_TEXT,
        "--date",
        "2026-12-26",
    ]
    argv += ["--out", str(tmp_path / "work")]
    for candidate in names:
        argv += ["--candidate", candidate]
    assert call(capsys, argv)["refused"] == "held"
    assert not git(ic, "status", "--porcelain") and not git(
        coder, "status", "--porcelain"
    )
    assert not (tmp_path / "work" / "submit.json").exists()


@needs_scoring
def test_partial_scores_add_and_replace(tmp_path, network, monkeypatch):
    monkeypatch.setitem(
        scoring.SCORES, "ex-nova-1", 52
    )  # one benchmark only, between two members
    record = decide(tmp_path, ["ex-nova-1", "ex-opus-5.6"])
    actions = {r["upstream_id"]: r["action"] for r in record["results"]}
    assert actions == {"ex-nova-1": "add", "ex-opus-5.6": "replace"}
    chosen = tool.select(tmp_path / "out.json", ["ex-nova-1", "ex-opus-5.6"])
    assert len(chosen["results"]) == 2


# --- records that match the table they are applied to --------------------------


def table_edition(ic: Path) -> str:
    """The one index edition of every current row of ``ic``'s score table."""
    from superclaude.cli.model_policy import policy

    (edition,) = policy.read_tiers((ic / TIER_PAGE).read_text()).editions
    return edition


def scored(work: Path, monkeypatch, ic: Path, scores: dict, names: list) -> dict:
    """The real scorer's record against ``ic``'s own table; only the pages are made up."""
    from superclaude.cli.model_policy import lookup

    page, edition = scoring.model_html, table_edition(ic)
    monkeypatch.setattr(
        scoring,
        "model_html",
        lambda slug, score: page(slug, score).replace(
            "v5.1 incorporates", f"{edition} incorporates"
        ),
    )
    for name, score in scores.items():
        monkeypatch.setitem(scoring.SCORES, lookup.page_slug(name), score)
    work.mkdir()
    done = scoring.run(work, names, "--tiers-page", str(ic / TIER_PAGE))
    assert done.exit_code == 0, done.output
    return load(work / "out.json")


def next_version(model: str, taken: set) -> str:
    """The next version of ``model`` that no list of the checkout holds."""
    head, number, tail = re.fullmatch(r"(.*?)(\d+)(\D*)", model).groups()
    step = 1
    while f"{head}{int(number) + step}{tail}" in taken:
        step += 1
    return f"{head}{int(number) + step}{tail}"


def current_names(ic: Path) -> dict:
    """``ic``'s placed Opus, Sonnet and Astra, each with an unused next version."""
    from superclaude.cli.model_policy import policy

    page = policy.read_tiers((ic / TIER_PAGE).read_text())
    placed = [model for tier in page.tiers.values() for model in tier.ids]
    taken = set(placed) | set(page.retired)
    old = {
        "opus": next(m for m in placed if m.startswith("claude-opus-")),
        "sonnet": next(m for m in placed if m.startswith("claude-sonnet-")),
        "astra": next(m for m in placed if m.endswith("-astra")),
    }
    return {key: (model, next_version(model, taken)) for key, model in old.items()}


def upgrade(work: Path, monkeypatch, ic: Path, extra: tuple = ()) -> tuple:
    """A real scorer record for the next Opus and Sonnet (and ``extra`` families)."""
    held = current_names(ic)
    wanted = ["opus", "sonnet", *extra]
    scores = {"opus": (50, 60), "sonnet": (45, 55), "astra": (58, 66)}
    table = {m: s for key, pair in held.items() for m, s in zip(pair, scores[key])}
    names = [held[key][1] for key in wanted]
    record = scored(work, monkeypatch, ic, table, names)
    assert {r["action"] for r in record["results"]} == {"replace"}, record["results"]
    return record, names


def reviewed(record: dict, ic: Path) -> dict:
    """A historical decision with made-up evidence shaped like the scorer's for ``ic``.

    The fixtures decide what moves; they carry no usable evidence.
    """
    record, edition = complete(record), table_edition(ic)
    for row in record["results"]:
        row["evidence"] = evidence = copy.deepcopy(row["evidence"])
        evidence["edition"] = edition
        if row.get("predecessor"):
            evidence["predecessor_edition"] = edition
            for key in ("scores", "price_per_million", "context_window_tokens"):
                evidence[f"predecessor_{key}"] = copy.deepcopy(evidence[key])
            evidence["price_increase"] = False
    return record


def items_block_submission(out: Path, capsys, data: dict) -> list:
    """Open updater items must hold every submission back; returns them."""
    first = data["entries"][0]
    assert first["side"] == "ic" and first["needs_recheck"], first
    step = call(capsys, ["next-submit", "--out", str(out)])
    assert step["refused"] == "items_open", step
    return first["person_items"]


# --- both real updaters -----------------------------------------------------------


# The tracked files under .dev/ that the updater's test runs read. Nothing else under
# .dev/ is copied: it holds working notes and records.
TEST_INPUTS = (
    ".dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md",
    ".dev/reflect/.gitignore",  # test_shadow_exit_script.py skips without the folder
    # test_issue_research_runner.py loads these frozen files
    ".dev/issues/1104/research/run.py",
    ".dev/issues/1104/research/score.py",
    ".dev/issues/1104/research/manifest.json",
    ".dev/issues/1104/research/RUNBOOK.md",
    ".dev/issues/1104/research/finish.py",
    # test_review_handoff_eval_combos.py skips a case without the past report
    ".dev/eval-workspaces/tasklist-review-panel/20261111-a1/COMBO-REPORT.md",
    # test_review_manifest.py pins these recorded runs and fails without them
    *(
        f".dev/reflect/pre-TASK-WF-{name}/panel/manifest.json"
        for name in RECORDED_SHADOW_RUNS
    ),
)


def copy_checkout(source: Path, target: Path) -> Path:
    """A disposable repository of the source's files: outside .dev/, plus TEST_INPUTS."""
    listed = git(source, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    tracked = git(source, "ls-files", "-z", "--cached").split("\0")
    for name in filter(None, listed.split("\0")):
        wanted = not name.startswith(".dev/") or (
            name in TEST_INPUTS and name in tracked
        )
        if not wanted or not (source / name).is_file():
            continue
        (target / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / name, target / name)
    make_repo(target, {})  # feature branch; origin/master and origin/integration set
    return target


def test_a_copy_keeps_the_tracked_test_input_and_no_other_working_file(tmp_path):
    assert all((REPO / name).is_file() for name in TEST_INPUTS)
    files = {name: "input\n" for name in TEST_INPUTS} | {".dev/notes.md": "x\n"}
    source = make_repo(tmp_path / "source", files)
    (source / ".dev/private.md").write_text("untracked\n")
    copy = copy_checkout(source, tmp_path / "copy")
    kept = {
        p.relative_to(copy).as_posix()
        for p in (copy / ".dev").rglob("*")
        if p.is_file()
    }
    assert kept == set(TEST_INPUTS)
    assert all((copy / name).read_text() == "input\n" for name in TEST_INPUTS)


def test_this_file_names_no_model_in_use():
    """The updater reruns every test file that names a model it replaces. This one needs
    a Coder checkout the updater does not have, so it must take names from the lists.

    Partial: it checks the menu's ids only, not display spellings, seat names or older
    lists. Each real run's checklist is what shows whether this file is named."""
    in_use = load(REPO / tool.LIST)["picker"]["show"]
    text = Path(__file__).read_text(encoding="utf-8")
    assert in_use and not [model for model in in_use if model in text]


def ic_order(ic: Path) -> tuple[dict, list, str]:
    """What a change must keep: tier slot lists, menu order and the GLM-last function."""
    data = load(ic / tool.LIST)
    source = (ic / MODELS_PY).read_text(encoding="utf-8")
    glm_last = re.search(r"^def glm_last\(.*?(?=^def |^class )", source, re.S | re.M)
    # Older IronClaude history has no glm_last; it must then stay absent.
    return data["tiers"], data["picker"]["show"], glm_last and glm_last.group(0)


def coder_at(pr: str, target: Path) -> Path:
    """A Coder repository holding the historical defaults of ``pr`` and today's tools."""
    before = FIXTURES / pr / "before"
    text = (before / "defaults.sh").read_bytes()
    allow = "templates/VSCode-AIDev02/image/bin/aienv-allowlist-check"
    files = {
        f"{tool.CODER_DEFAULTS}/VERSION": (before / "VERSION").read_text(),
        f"{tool.CODER_DEFAULTS}/CHANGELOG.md": (FIXTURES / "CHANGELOG.md").read_text(),
        f"{tool.CODER_DEFAULTS}/defaults.sha256": f"{hashlib.sha256(text).hexdigest()}  defaults.sh\n",
        f"{tool.CODER_DEFAULTS}/defaults.sh": text.decode(),
    }
    # Tools first, so that the origin references sit on the commit that holds them.
    (target / allow).parent.mkdir(parents=True)
    shutil.copy2(CODER / allow, target / allow)
    (target / allow).chmod(0o755)
    shutil.copytree(
        CODER / ".github/scripts",
        target / ".github/scripts",
        ignore=shutil.ignore_patterns("__pycache__"),
    )
    return make_repo(target, files)


class Pair:
    def __init__(self, tmp: Path) -> None:
        self.tmp = tmp
        self.ic = copy_checkout(REPO, tmp / "ic")
        self.coder = copy_checkout(CODER, tmp / "coder")
        self.base = tmp / "released.json"
        self.base.write_text((self.ic / tool.LIST).read_text())
        self.out = tmp / "out"

    def run(
        self, capsys, record: dict, names: list[str], extra: list[str] | None = None
    ) -> dict:
        path = self.tmp / "record.json"
        path.write_text(json.dumps(record))
        argv = [
            "run",
            "--decision",
            str(path),
            "--ic",
            str(self.ic),
            "--coder",
            str(self.coder),
        ]
        argv += [
            "--base-models",
            str(self.base),
            "--date",
            "2026-12-26",
            "--out",
            str(self.out),
        ]
        argv += ["--release", RELEASE_TEXT]
        for name in names:
            argv += ["--candidate", name]
        return update(capsys, argv + (extra or []))


def complete(record: dict) -> dict:
    """The Coder fixtures as the IronClaude updater requires them: evidence and groups."""
    example = load(FIXTURES / "contract" / "add-ranked-insertion.json")
    rows = record["results"]
    for row in rows:
        row["evidence"] = row.get("evidence") or example["results"][0]["evidence"]
    tiers = {r["candidate_id"]: {p["tier"] for p in r["placements"]} for r in rows}
    for row in rows:  # results that share a tier, directly or not, are one group
        linked: set[str] = set()
        grown = {row["candidate_id"]}
        while grown != linked:
            linked = grown
            grown = {a for a in tiers if any(tiers[a] & tiers[b] for b in linked)}
            grown |= linked
        row["group"] = sorted(linked)
    return record


def why_not_ready(updater: Path, repo: Path, record: Path, out: Path) -> str | None:
    """Why the IronClaude cases must skip, or None to run them and let them fail."""
    if not updater.is_file():
        return NO_UPDATER
    argv = [sys.executable, str(updater), "--decisions", str(record)]
    argv += ["--out", str(out), "--repo", str(repo)]
    env = updater_environment()
    done = subprocess.run(argv, cwd=repo, env=env, capture_output=True, text=True)
    try:
        result = load(out / "result.json")
    except (OSError, ValueError):
        result = {}
    if git(repo, "status", "--porcelain") or result.get("status") in (
        "ready",
        "needs_person",
    ):
        return None  # it edits files or claims success: any fault must show
    said = "IronClaude updater (issue 1707) does not apply a decision yet: "
    if "not available yet" in done.stdout + done.stderr:
        return said + f"exit {done.returncode}, it says the mode is not available yet"
    rows = result.get("records") or result.get("results") or []
    if done.returncode not in (0, 3) or not rows:
        return None  # a crash, or no readable result: never a skip
    seen = sorted({f"{r.get('status')} {r.get('reason') or ''}".strip() for r in rows})
    return said + f"exit {done.returncode}, no file changed ({'; '.join(seen)})"


def missing_part(updater: Path, scoring_part: str) -> str | None:
    """The part without which the updater cases cannot even be set up."""
    if not updater.is_file():
        return NO_UPDATER
    return NO_SCORING if absent(scoring_part) else None


@pytest.fixture(scope="session")
def ic_can_apply(tmp_path_factory):
    """One real replacement on a disposable copy decides whether the cases can run."""
    reason = missing_part(IC_UPDATER, SCORING_PART)
    if not reason:
        tmp = tmp_path_factory.mktemp("ic-probe")
        repo = copy_checkout(REPO, tmp / "ic")
        record = tmp / "record.json"
        record.write_text(json.dumps(newer_opus_and_sonnet(repo)[0]))
        (tmp / "out").mkdir()
        reason = why_not_ready(repo / tool.IC_UPDATER, repo, record, tmp / "out")
    if reason:
        pytest.skip(reason)


FAKE_UPDATER = """
import json, sys
from pathlib import Path
a = dict(zip(sys.argv[1::2], sys.argv[2::2]))
EDIT
RESULT
sys.exit(CODE)
"""
WRITE = "(Path(a['--out']) / 'result.json').write_text(json.dumps(RESULT_VALUE))"
EDITS = "Path(a['--repo'], 'a').write_text('wrong')"
UNAVAILABLE = "print('--decisions is not available yet', file=sys.stderr)"


@pytest.mark.parametrize(
    "result, code, edit, skips",
    [
        ({"records": [{"status": "held"}]}, 3, "", True),
        ({"records": [{"status": "applied"}]}, 0, "", True),  # no overall status
        (None, 1, UNAVAILABLE, True),  # says it cannot apply yet
        (None, 1, "", False),  # crashes and writes nothing: must show
        (None, 0, "", False),  # succeeds without a result: must show
        ({"status": "ready"}, 0, "", False),  # claims success, changes nothing
        ({"records": [{"status": "applied"}]}, 0, EDITS, False),
        (None, 1, EDITS, False),
    ],
    ids=[
        "all-held",
        "no-status",
        "unavailable",
        "crash",
        "no-result",
        "claims-ready",
        "edits",
        "edits-exit-1",
    ],
)
def test_readiness_is_judged_by_what_the_updater_does(
    tmp_path, result, code, edit, skips
):
    updater = tmp_path / "updater.py"
    write = WRITE.replace("RESULT_VALUE", repr(result)) if result else ""
    body = FAKE_UPDATER.replace("EDIT", edit).replace("RESULT", write)
    updater.write_text(body.replace("CODE", str(code)))
    repo = make_repo(tmp_path / "repo", {"a": "x\n"})
    record = tmp_path / "record.json"
    record.write_text(json.dumps({"results": [{}]}))
    (tmp_path / "out").mkdir()
    reason = why_not_ready(updater, repo, record, tmp_path / "out")
    assert (reason is not None) == skips


def test_a_part_that_is_not_installed_is_absent():
    assert absent("superclaude.cli.no_such_part")
    assert absent("no_such_package.part")
    assert not absent("superclaude.cli")


def test_a_part_that_is_installed_but_broken_is_not_skipped(tmp_path, monkeypatch):
    (tmp_path / "broken_part").mkdir()
    (tmp_path / "broken_part/__init__.py").write_text("import no_such_dependency\n")
    monkeypatch.syspath_prepend(str(tmp_path))
    assert not absent("broken_part")  # there, so its import runs and fails
    with pytest.raises(ModuleNotFoundError, match="no_such_dependency"):
        absent("broken_part.policy")


def test_the_updater_setup_names_the_part_that_is_missing(tmp_path):
    updater = tmp_path / "updater.py"
    assert missing_part(updater, "superclaude.cli.no_such_part") == NO_UPDATER
    updater.write_text("")
    assert missing_part(updater, "superclaude.cli.no_such_part") == NO_SCORING
    assert missing_part(updater, "superclaude.cli") is None


def newer_opus_and_sonnet(ic: Path) -> tuple[dict, list[str]]:
    """The 758 decision moved on to the next versions of ``ic``'s lists.

    Its evidence is a new family's, so the updater must hold it.
    """
    text = (FIXTURES / "758" / "decisions.json").read_text(encoding="utf-8")
    held = current_names(ic)
    for family in ("opus", "sonnet"):
        current, following = held[family]
        text = text.replace(f"claude-{family}-5-6", f"<{family}>")
        text = text.replace(f"claude-{family}-5-5", current)
        text = text.replace(f"<{family}>", following)
    record = complete(json.loads(text))
    return record, [r["upstream_id"] for r in record["results"]]


@needs_scoring
@needs_ic
@needs_coder
def test_replacement_in_both_holds_submission_and_reruns_unchanged(
    tmp_path, capsys, network, monkeypatch
):
    pair = Pair(tmp_path)
    record, names = upgrade(tmp_path / "scoring", monkeypatch, pair.ic)
    tiers, show, glm_last = ic_order(pair.ic)
    data = pair.run(capsys, record, names)
    assert [e["side"] for e in data["entries"]] == ["ic", "coder"]
    assert {e["command"] for e in data["entries"]} == {"/sc:pr-submit --monitor 3"}
    assert not git(pair.ic, "diff", "--", GLM_ROUTING)
    moved = {r["predecessor"]: r["upstream_id"] for r in record["results"]}
    assert ic_order(pair.ic) == (tiers, [moved.get(m, m) for m in show], glm_last)
    assert items_block_submission(pair.out, capsys, data)
    changed = git(pair.ic, "diff"), git(pair.coder, "diff")
    assert pair.run(capsys, record, names) == data
    (pair.out / "submit.json").unlink()  # as if stopped after both edits
    assert pair.run(capsys, record, names)["entries"] == data["entries"]
    assert (git(pair.ic, "diff"), git(pair.coder, "diff")) == changed


def applied_opus_and_sonnet(ic: Path) -> dict:
    """The 758 decision for the change ``ic``'s lists already hold."""
    from superclaude.cli.model_policy import policy

    page = policy.read_tiers((ic / TIER_PAGE).read_text())
    held = current_names(ic)
    text = (FIXTURES / "758" / "decisions.json").read_text(encoding="utf-8")
    for family in ("opus", "sonnet"):
        current = held[family][0]
        earlier = max(
            (m for m in page.retired if m.startswith(f"claude-{family}-")),
            key=lambda m: [int(part) for part in re.findall(r"\d+", m)],
        )
        text = text.replace(f"claude-{family}-5-6", f"<{family}>")
        text = text.replace(f"claude-{family}-5-5", earlier)
        text = text.replace(f"<{family}>", current)
    return json.loads(text)


@needs_ic
@needs_coder
def test_an_already_applied_record_changes_and_submits_nothing(tmp_path, capsys):
    pair = Pair(tmp_path)
    record = reviewed(applied_opus_and_sonnet(pair.ic), pair.ic)
    names = [r["upstream_id"] for r in record["results"]]
    assert pair.run(capsys, record, names)["status"] == "no_change"
    assert not git(pair.ic, "status", "--porcelain")
    assert not git(pair.coder, "status", "--porcelain")
    assert not (pair.out / "submit.json").exists()


@needs_ic
@needs_coder
def test_an_already_applied_record_with_invalid_evidence_is_refused(tmp_path, capsys):
    """The same change carrying a new model's evidence is refused, not "no change"."""
    pair = Pair(tmp_path)
    record = complete(applied_opus_and_sonnet(pair.ic))
    names = [r["upstream_id"] for r in record["results"]]
    assert pair.run(capsys, record, names)["refused"] == "ic_held"
    assert not git(pair.ic, "status", "--porcelain")
    assert not git(pair.coder, "status", "--porcelain")
    assert not (pair.out / "submit.json").exists()


def exports(path: Path) -> dict[str, str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    return dict(
        line[len("export ") :].split("=", 1)
        for line in lines
        if line.startswith("export ")
    )


def check_addition(tmp_path: Path, capsys, record: dict) -> None:
    """Require the record's one new model, at the rank the record decides, in both."""
    pair = Pair(tmp_path)
    (added,) = record["results"]
    model = added["upstream_id"]
    (placed,) = added["placements"]
    tier_name, rank = placed["tier"], placed["index"]
    assert rank == 1  # between the two members, so it has a neighbour before it
    path = tmp_path / "addition.json"
    path.write_text(json.dumps(record))
    argv = ["new-slots", "--decision", str(path), "--candidate", model]
    argv += ["--coder", str(pair.coder), "--base-models", str(pair.base)]
    argv += ["--release", RELEASE_TEXT, "--date", "2026-12-26", "--out", str(pair.out)]
    (handoff,) = call(capsys, argv)["ironclaude_handoff"]
    # Field names follow the updater's requirements; recheck them when it exists.
    values = {
        "display_name": "Claude Nova 1",
        "provider": "Anthropic",  # exactly as the score table's heading spells it
        "class": "nova",  # a class is a family; a new one is its own
        "picker_after": placed["before"][rank - 1],
        "slots": {tier_name: handoff["slot"]},
    }
    extras = tmp_path / "extras.json"
    extras.write_text(
        json.dumps({"schema": "model-update-extras/1", "models": {model: values}})
    )
    tiers, show, glm_last = ic_order(pair.ic)
    data = pair.run(capsys, record, [model], ["--extras", str(extras)])
    assert data.get("status") == "ready_to_test", data
    after_tiers, after_show, after_glm = ic_order(pair.ic)
    tier = after_tiers[tier_name]
    assert {t: v["models_env"] for t, v in after_tiers.items()} == {
        t: v["models_env"] for t, v in tiers.items()
    }
    assert [m for m in after_show if m != model] == show and model in after_show
    assert after_glm == glm_last and not git(pair.ic, "diff", "--", GLM_ROUTING)
    # the model joins the provider's existing table; no second heading appears
    page = (pair.ic / TIER_PAGE).read_text(encoding="utf-8")
    headings = re.findall(r"(?m)^\*\*(.+?)\*\*$", page)
    assert [h for h in headings if h.lower() == "anthropic"] == ["Anthropic"]
    table = page.split("\n**Anthropic**\n", 1)[1].split("\n**", 1)[0]
    assert values["display_name"] in table
    assert tier["order_env"].index(handoff["slot"]) == rank
    coder = exports(pair.coder / tool.CODER_DEFAULTS / "defaults.sh")
    assert coder[handoff["slot"]] == model
    assert (handoff["rank_index"], handoff["slot_order"]) == (rank, tier["order_env"])


@needs_scoring
@needs_ic
@needs_coder
def test_a_partial_score_addition_reaches_both(tmp_path, network, monkeypatch, capsys):
    """Not satisfied by a no-op: one benchmark only, between the two Tier 1a members."""
    held = current_names(REPO)
    scores = {held["opus"][0]: 55, held["sonnet"][0]: 50, "claude-nova-1": 52}
    record = scored(tmp_path / "scoring", monkeypatch, REPO, scores, ["claude-nova-1"])
    assert record["results"][0]["action"] == "add"
    check_addition(tmp_path, capsys, record)
    assert record == load(tmp_path / "scoring" / "out.json")  # nothing was rewritten


@needs_ic
@needs_coder
def test_a_replacement_without_predecessor_evidence_is_refused(tmp_path, capsys):
    """A replacement carrying a new model's evidence: refused, nothing changed."""
    pair = Pair(tmp_path)
    record, names = newer_opus_and_sonnet(pair.ic)
    assert pair.run(capsys, record, names)["refused"] == "ic_held"
    assert not git(pair.ic, "status", "--porcelain")
    assert not git(pair.coder, "status", "--porcelain")
    assert not (pair.out / "submit.json").exists()


@needs_scoring
@needs_ic
@needs_coder
def test_evidence_read_on_an_older_edition_is_held(
    tmp_path, capsys, network, monkeypatch
):
    pair = Pair(tmp_path)
    record, names = upgrade(tmp_path / "scoring", monkeypatch, pair.ic)
    for row in record["results"]:
        row["evidence"]["predecessor_edition"] = "v0.1"
    assert pair.run(capsys, record, names)["refused"] == "ic_held"
    rows = load(pair.out / "ic" / "result.json")["records"]
    assert {(r["status"], r["reason"]) for r in rows} == {("held", "edition_changed")}
    assert not git(pair.ic, "status", "--porcelain")
    assert not git(pair.coder, "status", "--porcelain")
    assert not (pair.out / "submit.json").exists()


@needs_coder
@pytest.mark.parametrize("fault", ["dirty", "integration"])
def test_a_dirty_or_integration_checkout_stops_a_real_run(tmp_path, capsys, fault):
    pair = Pair(tmp_path)
    if fault == "dirty":
        (pair.ic / "README.md").write_text("half finished\n")
    else:
        git(pair.ic, "checkout", "-qB", "integration")
    record = load(FIXTURES / "758" / "decisions.json")
    names = [r["upstream_id"] for r in record["results"]]
    refused = pair.run(capsys, record, names)["refused"]
    assert refused == ("dirty" if fault == "dirty" else "branch")
    assert not git(pair.coder, "status", "--porcelain")
    assert not (pair.out / "submit.json").exists()


@needs_scoring
@needs_ic
@needs_coder
def test_only_the_named_pair_of_a_two_pair_record_changes(
    tmp_path, capsys, network, monkeypatch
):
    """The Opus and Sonnet change is linked; Astra is a separate one. Name only Astra."""
    pair = Pair(tmp_path)
    record, names = upgrade(tmp_path / "scoring", monkeypatch, pair.ic, ("astra",))
    others, astra = names[:2], names[2]
    data = pair.run(capsys, record, [astra])
    assert [e["side"] for e in data["entries"]] == ["ic", "coder"]
    for repo in (pair.ic, pair.coder):
        changed = git(repo, "diff")
        assert astra in changed
        assert not [name for name in others if name in changed]


@needs_scoring
@needs_ic
@needs_coder
def test_two_overlapping_runs_let_only_one_edit(tmp_path, capsys, network, monkeypatch):
    pair = Pair(tmp_path)
    record, names = upgrade(tmp_path / "scoring", monkeypatch, pair.ic)
    path = tmp_path / "record.json"
    path.write_text(json.dumps(record))
    argv = [sys.executable, str(tool.__file__), "run", "--decision", str(path)]
    argv += ["--ic", str(pair.ic), "--coder", str(pair.coder)]
    argv += ["--release", RELEASE_TEXT]
    argv += ["--base-models", str(pair.base), "--date", "2026-12-26"]
    for name in names:
        argv += ["--candidate", name]
    runs = [
        subprocess.Popen(
            [*argv, "--out", str(tmp_path / f"out{n}")],
            stdout=subprocess.PIPE,
            text=True,
            env=updater_environment(),
        )
        for n in (1, 2)
    ]
    answers = [json.loads(run.communicate()[0]) for run in runs]
    refused = [a["refused"] for a in answers if "refused" in a]
    assert len(refused) == 1 and refused[0] in ("busy", "dirty"), answers


def in_place(record: dict) -> dict:
    """Today's rule for a replacement: the new model keeps its predecessor's position."""
    for row in record["results"]:
        for placed in row["placements"]:
            before = placed["before"]
            placed["index"] = before.index(row["predecessor"])
            placed["after"] = [
                row["upstream_id"] if m == row["predecessor"] else m for m in before
            ]
    return record


@needs_coder
def test_todays_policy_on_pre_astra_data_coder_side_alone(tmp_path):
    """Today's replacement rule on historical data; not a recreation of pull request 1457."""
    coder = coder_at("693", tmp_path / "coder")
    path = tmp_path / "record.json"
    path.write_text(json.dumps(in_place(load(FIXTURES / "693" / "decisions.json"))))
    defaults = coder / tool.CODER_DEFAULTS / "defaults.sh"
    before = exports(defaults)
    argv = [sys.executable, str(coder / tool.CODER_UPDATER), "--decisions", str(path)]
    argv += ["--defaults-dir", str(defaults.parent), "--date", "2026-12-17"]
    argv += ["--base-models", str(FIXTURES / "base-models.json")]
    argv += ["--paired-models", str(FIXTURES / "paired-models.json")]
    argv += ["--ironclaude-release", "synthetic", "--out", str(tmp_path / "out")]
    done = subprocess.run(argv, capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr
    git(coder, "apply", str(tmp_path / "out" / "change.patch"))
    after = exports(defaults)
    assert after["T0Model01"] == before["T0Model01"]  # the first model stays first
    old, new = astra_pair()
    assert (before["T0Model02"], after["T0Model02"]) == (old, new)


def astra_pair() -> tuple[str, str]:
    """(old, new) of the historical Astra replacement, as its decision records them."""
    row = load(FIXTURES / "693" / "decisions.json")["results"][0]
    return row["predecessor"], row["upstream_id"]


def old_effort(model: str) -> str:
    """The effort ``model`` had in the pinned settings from before the change."""
    settings = load(PINNED / "astra" / "user_settings_defaults.json.pinned")
    return settings["modelSettings"][model]["effortLevel"]


@needs_ic
@needs_coder
def test_an_effort_that_is_not_the_predecessors_is_held(tmp_path, capsys):
    """The unchanged decision claims to inherit the effort but names another one."""
    ic = data_replay(ASTRA_DATA, tmp_path / "ic")
    coder = coder_at("693", tmp_path / "coder")
    path = tmp_path / "record.json"
    record = reviewed(in_place(load(FIXTURES / "693" / "decisions.json")), ic)
    assert record["results"][0]["settings"]["effort"] != old_effort(astra_pair()[0])
    path.write_text(json.dumps(record))
    out = tmp_path / "out"
    argv = ["run", "--decision", str(path), "--ic", str(ic), "--coder", str(coder)]
    argv += ["--base-models", str(FIXTURES / "base-models.json")]
    argv += ["--release", RELEASE_TEXT, "--date", "2026-12-17", "--out", str(out)]
    for row in record["results"]:
        argv += ["--candidate", row["upstream_id"]]
    assert update(capsys, argv)["refused"] == "ic_held"
    rows = load(out / "ic" / "result.json")["records"]
    assert {r["reason"] for r in rows} == {"effort_conflict"}
    assert not git(ic, "status", "--porcelain")
    assert not git(coder, "status", "--porcelain")


@needs_ic
@needs_coder
def test_todays_policy_on_pre_astra_data_in_both_holds_submission(tmp_path, capsys):
    """Today's replacement rule on historical data; not a recreation of pull request 1457."""
    ic = data_replay(ASTRA_DATA, tmp_path / "ic")
    coder = coder_at("693", tmp_path / "coder")
    path = tmp_path / "record.json"
    record = reviewed(in_place(load(FIXTURES / "693" / "decisions.json")), ic)
    for row in record["results"]:  # the fixture's effort is Coder's own default
        row["settings"]["effort"] = old_effort(row["predecessor"])
    path.write_text(json.dumps(record))
    out = tmp_path / "out"
    _, show, glm_last = ic_order(ic)
    argv = ["run", "--decision", str(path), "--ic", str(ic), "--coder", str(coder)]
    argv += ["--base-models", str(FIXTURES / "base-models.json")]
    argv += ["--release", RELEASE_TEXT]
    argv += ["--date", "2026-12-17", "--out", str(out)]
    for row in record["results"]:
        argv += ["--candidate", row["upstream_id"]]
    assert update(capsys, argv)["status"] == "ready_to_test"
    assert ic_order(ic)[1:] == (
        [dict([astra_pair()]).get(m, m) for m in show],
        glm_last,
    )
    slot = exports(coder / tool.CODER_DEFAULTS / "defaults.sh")["T0Model02"]
    assert slot == astra_pair()[1]
    data = load(out / "submit.json")
    assert [e["side"] for e in data["entries"]] == ["ic", "coder"]
    items_block_submission(out, capsys, data)


@needs_coder
@pytest.mark.parametrize("rank, order", [(0, "312"), (1, "132"), (2, "123")])
def test_addition_coder_side_alone_places_the_new_model(tmp_path, rank, order):
    """Runs today: Coder gets the new slot and hands its rank to IronClaude."""
    record = load(FIXTURES / "contract" / "add-ranked-insertion.json")
    index = {1: 0, 0: 1, 2: 2}[rank]  # the fixture lists middle, first, last
    record["results"] = [record["results"][index]]
    model = record["results"][0]["upstream_id"]
    slots = [f"T2Model0{n}" for n in order]
    base = load(FIXTURES / "add" / "base-models.json")
    paired = copy.deepcopy(base)
    paired["tiers"]["tier2"]["order_env"] = slots
    text = (FIXTURES / "add" / "defaults.sh").read_bytes()
    folder = tmp_path / "defaults"
    folder.mkdir()
    (folder / "defaults.sh").write_bytes(text)
    (folder / "defaults.sha256").write_text(
        f"{hashlib.sha256(text).hexdigest()}  defaults.sh\n"
    )
    (folder / "VERSION").write_text("20270101-1\n")
    shutil.copy(FIXTURES / "CHANGELOG.md", folder / "CHANGELOG.md")
    for name, data in {"record": record, "base": base, "paired": paired}.items():
        (tmp_path / f"{name}.json").write_text(json.dumps(data))
    out = tmp_path / "out"
    argv = [sys.executable, str(CODER / tool.CODER_UPDATER)]
    argv += [
        "--decisions",
        str(tmp_path / "record.json"),
        "--defaults-dir",
        str(folder),
    ]
    argv += ["--base-models", str(tmp_path / "base.json")]
    argv += ["--paired-models", str(tmp_path / "paired.json")]
    argv += ["--ironclaude-release", "synthetic", "--date", "2027-01-05"]
    done = subprocess.run([*argv, "--out", str(out)], capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr
    report = load(out / "report.json")
    assert f"+export T2Model03={model}\n" in (out / "change.patch").read_text()
    assert report["ironclaude_handoff"] == [
        {
            "tier": "tier2",
            "slot": "T2Model03",
            "model": model,
            "rank_index": rank,
            "slot_order": slots,
        }
    ]
    assert report["delivery"]["hold"] == "ironclaude_compatibility_unconfirmed"


# --- historical model data on today's application, both sides ---------------------


# The model data files each historical change edited, as they were just before it
# (7c2f5426d~1 and 7d7378881~1), pinned so that no history or fetch is needed.
PINNED = REPO / "tests/skills/fixtures/model_update"
DATA = "src/superclaude/cli/review/data"
PAGES = [tool.LIST, TIER_PAGE, "src/superclaude/skills/ccsession-tag/README.md"]
ASTRA_DATA = (
    "astra",
    [
        *PAGES,
        "src/superclaude/cli/user_settings_defaults.json",
        "docs/getting-started/installation.md",
    ],
)
OPUS_DATA = (
    "opus_sonnet",
    [
        *PAGES,
        f"{DATA}/review-tiers.default.json",
        f"{DATA}/review-panel.wonsol.json",
        # The seat-picking code of that time: the old tier data has no stand-ins, which
        # today's rules require. This replay covers the historical rules ONLY; today's
        # rules are covered by the replacement cases on current lists.
        "src/superclaude/cli/review/panel.py",
        "src/superclaude/cli/reflect/runner.py",
        "docs/reference/review-panel-live7.md",
        "docs/swarm/env-readiness.md",
    ],
    ["src/superclaude/agents/decide-seat-*.md"],  # there were no decide seats then
)


def fallback_values(path: Path) -> dict:
    """The model data models.py itself holds, used when the model list is unreadable."""
    minimal = runpy.run_path(str(path))["_MINIMAL"]
    claude = minimal["profiles"]["claude"]
    return {
        "model": claude["model"],
        "label": claude["label"],
        "show": minimal["picker"]["show"],
    }


def put_old_fallback(target: Path) -> None:
    """models.py is code, so today's file stays; only its three old values go back."""
    path = target / MODELS_PY
    old = fallback_values(PINNED / "opus_sonnet" / "models.py.pinned")
    new = fallback_values(path)
    text = path.read_text(encoding="utf-8")
    start = text.index("\n_MINIMAL = {")
    end = text.index("\n}\n", start)
    block = text[start:end]
    for field, value in new.items():
        was = f'"{field}": {json.dumps(old[field])}'
        now = f'"{field}": {json.dumps(value)}'
        assert block.count(now) == 1 and old[field] != value, now
        block = block.replace(now, was)
    path.write_text(text[:start] + block + text[end:], encoding="utf-8")
    assert fallback_values(path) == old


def data_replay(pinned: tuple, target: Path) -> Path:
    """Today's whole application, with the pinned old model data laid over it.

    A replay of historical model DATA, not of an exact historical checkout: today's
    updater needs files that did not exist then.
    """
    folder, names, *absent = pinned
    copy_checkout(REPO, target)
    for name in names:
        shutil.copy2(PINNED / folder / f"{Path(name).name}.pinned", target / name)
    if folder == "opus_sonnet":
        put_old_fallback(target)
    for pattern in absent[0] if absent else []:  # files that did not exist then
        for path in target.glob(pattern):
            path.unlink()
    git(target, "commit", "-qam", f"pinned model data: {folder}")
    for name in ("master", "integration"):
        git(target, "update-ref", f"refs/remotes/origin/{name}", "HEAD")
    return target


@needs_ic
@needs_coder
@pytest.mark.parametrize(
    "pr, outcome",
    [
        # Pull request 1457 also moved Astra to the front on an owner's order, which
        # the updater must not do by itself: it is expected to hold.
        ("693", "ic_held"),
        ("758", "ready_to_test"),
    ],
    ids=["astra-owner-order-holds", "opus-sonnet-historical-seat-rules"],
)
def test_historical_data_replay_in_both(tmp_path, capsys, pr, outcome):
    pinned = ASTRA_DATA if pr == "693" else OPUS_DATA
    ic = data_replay(pinned, tmp_path / "ic")
    coder = coder_at(pr, tmp_path / "coder")
    record = reviewed(load(FIXTURES / pr / "decisions.json"), ic)
    path = tmp_path / "record.json"
    path.write_text(json.dumps(record))
    argv = ["run", "--decision", str(path)]
    argv += ["--ic", str(ic), "--coder", str(coder), "--release", RELEASE_TEXT]
    argv += ["--base-models", str(FIXTURES / "base-models.json")]
    argv += ["--date", "2026-12-22", "--out", str(tmp_path / "out")]
    for row in record["results"]:
        argv += ["--candidate", row["upstream_id"]]
    data = update(capsys, argv)
    assert data.get("refused", data.get("status")) == outcome
    if outcome == "ready_to_test":
        assert (coder / tool.CODER_DEFAULTS / "defaults.sh").read_bytes() == (
            FIXTURES / pr / "after" / "defaults.sh"
        ).read_bytes()
        listed = (ic / tool.LIST).read_text()
        for row in record["results"]:
            assert row["upstream_id"] in listed
        # the old fallback values are replaced by today's again
        assert fallback_values(ic / MODELS_PY) == fallback_values(REPO / MODELS_PY)
    else:
        result = load(tmp_path / "out" / "ic" / "result.json")
        rows = result.get("records") or result.get("results")
        assert any(r["status"] == "held" for r in rows)  # a rejected input is not
        assert "edition_changed" not in {r["reason"] for r in rows}, rows
        assert not git(ic, "status", "--porcelain")
        assert not git(coder, "status", "--porcelain")


@needs_scoring
@needs_ic
@needs_coder
def test_a_coder_refusal_after_the_ironclaude_change_leaves_both_untouched(
    tmp_path, capsys, network, monkeypatch
):
    pair = Pair(tmp_path)
    record, names = upgrade(tmp_path / "scoring", monkeypatch, pair.ic)
    (pair.coder / tool.CODER_DEFAULTS / "defaults.sha256").write_text(
        "0  defaults.sh\n"
    )
    git(pair.coder, "add", "-A")
    git(pair.coder, "commit", "-qm", "break")
    for name in ("master", "integration"):
        git(pair.coder, "update-ref", f"refs/remotes/origin/{name}", "HEAD")
    assert pair.run(capsys, record, names)["refused"] == "coder_refused"
    assert not git(pair.ic, "status", "--porcelain")
    assert not git(pair.coder, "status", "--porcelain")
    assert not (pair.out / "submit.json").exists()
