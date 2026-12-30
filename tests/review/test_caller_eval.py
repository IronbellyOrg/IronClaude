"""Cases, freeze, runner and scorer of the review evaluation (issue 1115, part 1b). No model, no network."""

from __future__ import annotations

import io
import json
import os
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review.caller_eval import cases

CODE_ITEMS = [
    {"id": f"K{i}", "blocking": i <= 3, "text": f"x.py defect {i}", "quote": f"q{i}"}
    for i in range(1, 7)
]


def cli(*args):
    return CliRunner().invoke(main, ["review", "caller-eval", *map(str, args)])


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data if isinstance(data, str) else json.dumps(data))


def add(tar, name, text):
    info = tarfile.TarInfo(f".dev/{cases.PANEL}/{name}")
    info.size = len(text)
    tar.addfile(info, io.BytesIO(text.encode()))


def archive(dev, extra=()):
    (dev / cases.PANEL).mkdir(parents=True, exist_ok=True)
    with tarfile.open(dev / cases.ARCHIVE, "w:gz") as tar:
        for cid, (plan_dir, spec_dir) in cases.HELD_OUT.items():
            truth = {
                "items": [
                    {
                        "id": "G1",
                        "blocking_in_implement": True,
                        "description": f"{cid} secret answer",
                        "plan_quote": "p",
                    }
                ]
            }
            add(tar, f"{plan_dir}/{cid}/candidate.md", "a plan")
            add(tar, f"{plan_dir}/{cid}/ground-truth.json", json.dumps(truth))
            add(tar, f"{spec_dir}/{cid}/source.md", "a source")
        for name in extra:
            add(tar, name, "x")


@pytest.fixture
def sources(tmp_path, monkeypatch):
    dev, out = tmp_path / ".dev", tmp_path / "out"

    def fake_git(repo, *args):
        if args[0] == "rev-list":
            return "abc123\n"
        if args[1].endswith("ledger.json"):
            return json.dumps(
                {
                    "defects": [
                        {
                            "id": "D01",
                            "title": "t",
                            "what_goes_wrong": "w",
                            "quote": "q",
                        }
                    ]
                }
            )
        return "the specification"

    monkeypatch.setattr(cases, "_git", fake_git)
    monkeypatch.setattr(
        cases,
        "COUNTS",
        {
            "SPEC-44": (1, 1),
            **{c: (1, 1) for c in cases.HELD_OUT},
            **{c: (0, 0) for c in cases.AUTHORED},
        },
    )
    write(dev / cases.REGRADE, {"set_B": ["D01"]})
    write(
        dev / cases.PACKAGES,
        {
            "packages": {
                c: {
                    "base": "b1",
                    "masked_paths": [],
                    "candidate": f".dev/tasks/done/{c}/p.md",
                }
                for c in cases.HELD_OUT
            }
        },
    )
    archive(dev)
    for cid in cases.AUTHORED:
        folder = out / "authored" / cid
        write(folder / "case.json", {"args": {"spec-panel": {"spec": "spec.md"}}})
        items = CODE_ITEMS if cid.startswith("SD-") else []
        write(folder / "key.json", {"callers": ["spec-panel"], "items": items})
        write(folder / "input" / "spec.md", "a spec")
        write(folder / "input" / "x.py", "pass")
    return dev, out


def test_cases_build_twelve_folders_keys_and_hashes(sources):
    dev, out = sources
    result = cli("cases", "--dev", dev, "--out", out)
    assert result.exit_code == 0, result.output
    assert (
        len(list((out / "cases").iterdir()))
        == len(list((out / "keys").iterdir()))
        == 12
    )
    listed = json.loads((out / "cases.json").read_text())["files"]
    assert listed["keys/SPEC-44.json"] == cases.sha(
        (out / "keys/SPEC-44.json").read_bytes()
    )
    case = json.loads((out / "cases/HO-2/case.json").read_text())
    assert case["base"] == "b1" and ".dev/tasks/done/HO-2" in case["answer_sources"]


@pytest.mark.parametrize(
    ("break_it", "named"),
    [
        (lambda dev, out: (dev / cases.REGRADE).unlink(), "ledger-regrade.json"),
        (
            lambda dev, out: archive(
                dev, ["20261116-holdout/author-out-batch1/HO-2/../x"]
            ),
            "would leave its folder",
        ),
        (
            lambda dev, out: write(out / "authored/CL-2/input/spec.md", "Drift: here"),
            "names an answer class",
        ),
        (lambda dev, out: write(dev / cases.REGRADE, {}), "has another shape"),
        (
            lambda dev, out: write(
                out / "authored/SD-1/input/spec.md", "x.py defect 1"
            ),
            "text of a key item",
        ),
        (
            lambda dev, out: write(
                out / "authored/SD-2/key.json", {"callers": [], "items": []}
            ),
            "needs six items",
        ),
    ],
)
def test_cases_refuses_a_bad_source_and_writes_nothing(sources, break_it, named):
    dev, out = sources
    break_it(dev, out)
    result = cli("cases", "--dev", dev, "--out", out)
    assert result.exit_code != 0 and named in result.output
    assert not (out / "cases.json").exists()


@pytest.fixture
def built(sources, tmp_path):
    dev, out = sources
    assert cli("cases", "--dev", dev, "--out", out).exit_code == 0
    package = tmp_path / "package" / "caller_eval"
    for name in cases.SCORER:
        write(package / name, name)
    return out, package


def test_freeze_then_any_change_is_named(built):
    out, package = built
    assert cases.check_frozen(out, package) == [] and not (out / "freeze.json").exists()
    frozen = json.loads(cases.freeze(out, package).read_text())
    assert frozen["run_model"] == "claude-sonnet-5-6"
    assert len(frozen["order"]) == 23 + 20 and frozen["order"] == cases.run_order()
    assert cases.check_frozen(out, package) == []
    write(out / "keys/CL-1.json", "{}")
    write(package / "judge-prompt.md", "other")
    write(out / "cases/CL-1/input/new.md", "x")
    (out / "cases/CL-2/input/spec.md").unlink()
    assert cases.check_frozen(out, package) == [
        "missing: cases/CL-2/input/spec.md",
        "changed: cases/CL-1/input/new.md",
        "changed: code:judge-prompt.md",
        "changed: keys/CL-1.json",
    ]


def test_a_change_to_any_scoring_file_is_named(built, monkeypatch, tmp_path):
    out, package = built
    override = write(tmp_path / "tiers.json", "one") or tmp_path / "tiers.json"
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_TIERS", str(override))
    cases.freeze(out, package)
    for name in cases.SCORER:
        write(package / name, "changed")
        assert cases.check_frozen(out, package) == [f"changed: code:{name}"]
        write(package / name, name)
    write(override, "two")
    assert cases.check_frozen(out, package) == ["changed: code:tier-override"]
    assert {"run.py", "cases.py", "../decide/eval/evidence.py"} <= set(cases.SCORER)
    assert all((Path(cases.__file__).parent / name).is_file() for name in cases.SCORER)


@pytest.mark.parametrize(
    "damage",
    [
        lambda listing: "not json",
        lambda listing: json.dumps([1]),
        lambda listing: json.dumps({"files": []}),
        lambda listing: json.dumps({"files": {k: v for k, v in listing.items() if "CL-2" not in k}}),
        lambda listing: json.dumps({"files": {**listing, "keys/OTHER.json": "0"}}),
        lambda listing: None,
    ],
)  # fmt: skip
def test_a_damaged_case_list_is_refused(built, damage):
    out, package = built
    path = out / "cases.json"
    text = damage(json.loads(path.read_text())["files"])
    if text is None:
        path.unlink()
    else:
        write(path, text)
    assert any("cases.json" in p for p in cases.check_frozen(out, package))
    with pytest.raises(Exception, match="cannot freeze: cases.json"):
        cases.freeze(out, package)
    assert not (out / "freeze.json").exists()


def test_freeze_refuses_a_missing_file(built):
    out, package = built
    shutil.rmtree(package)
    with pytest.raises(Exception, match="cannot freeze, missing: code:score.py"):
        cases.freeze(out, package)
    assert not (out / "freeze.json").exists()
    assert "missing: code:score.py" in cases.check_frozen(out, package)


# ---------------------------------------------------------------- run

from superclaude.cli.review import panel  # noqa: E402
from superclaude.cli.review.caller_eval import run as runs  # noqa: E402

SEATS = ["claude-sonnet-5-6", "claude-haiku-5-5"]
SECRET = "not-a-real-credential-value"
CARD = (
    "## Findings block\n\n```findings-v2\n"
    + json.dumps(
        {
            "id": "F1",
            "severity": "MINOR",
            "blocking": False,
            "category": "other",
            "lens": "reflect-pre",
            "claim": "c",
            "refs": ["R-1"],
            "citations": [
                {"role": "plan", "path": "plan.md", "line_start": 1, "line_end": 1}
            ],
            "coverage_rows": ["R-1"],
        }
    )
    + "\n```\n"
)


def files_of(caller, mode):
    """The report files of one normal run, shaped like the recorded ones (artifacts/walk.md)."""
    resolution = {
        "reviewers": [{"reviewer_id": f"r{i}", "model": m} for i, m in enumerate(SEATS)]
    }
    if caller == "spec-panel":
        return {
            "resolution.json": resolution,
            "ledger.json": {
                "rounds": [
                    {
                        "reviewers": [
                            {"reviewer_id": f"r{i}", "block_ok": True} for i in range(2)
                        ]
                    }
                ],
                "rows": [{"lid": "L1", "blocking": True, "claim": "c", "anchor": "a"}],
            },
            "merged-report.md": "# merged\n\nverdict: FAIL\n",
        }
    contract = {
        "merge_method": "adversarial",
        "adversarial_unavailable": False,
        "tier_reached": 2,
        "finding_counts": {"blocking": 0},
    }
    out = {"REPORT.md": "report\n", "return-contract.yaml": contract}
    if mode == "pre":
        contract["telemetry"] = {"t2_engine_effective": "panel"}
        out["panel/resolution.json"] = resolution
        out["panel/manifest.json"] = {"reviewers_complete": 2, "reviewers_resolved": 2}
        out["panel/cards/reviewer-1.md"] = out["panel/cards/reviewer-2.md"] = CARD
    else:
        contract["reviewer_models"] = ["haiku", "opus"]
        contract["reviewer_cards"] = ["a", "b"]
    return out


class Fake:
    """A proxy and a child process that leave the files a real run leaves."""

    def __init__(self, caller="spec-panel", mode=None):
        self.files = files_of(caller, mode)
        served = SEATS if mode != "post" else ["claude-haiku-5-5", "claude-opus-5-6"]
        self.agents = [(f"a{i}", m, m) for i, m in enumerate(served)]
        self.agents.append(("v1", "claude-gw-tier1b[1m]", "claude-sonnet-5-6"))
        self.served = ["claude-sonnet-5-6"]
        self.used = {m for _, m, _ in self.agents} | {"claude-sonnet-5-6"}
        self.tools, self.code, self.order, self.seen = [], 0, [], {}

    def open_proxy(self, slot, *, upstream, logfile):
        lines = [f"t RESPONSE backend served model={m}" for m in self.served]
        lines += [f"t AGENT asked={a} agent={i} served={m}" for i, a, m in self.agents]
        stamped = [line.replace("t ", "2026-12-30T10:00:00 ", 1) for line in lines]
        logfile.write_text("\n".join(stamped) + "\n")
        fake = self

        class Handle:
            url = "http://127.0.0.1:1"

            def stop(self, child=None):
                fake.order.append("proxy stopped")

        fake.order.append("proxy started")
        return Handle()

    def process_cls(self, **kwargs):
        fake = self

        class Process:
            def start(self):
                fake.ran(kwargs)
                return self

            def wait(self):
                return fake.code

            def terminate(self):
                fake.order.append("terminated")

        return Process()

    def ran(self, kwargs):
        scratch = kwargs["cwd"]
        private = scratch / "home/.claude"
        skills = private / "skills"
        self.seen = {
            "scratch": scratch,
            "env": kwargs["env_vars"],
            "settings": json.loads((private / "settings.json").read_text()),
            "kwargs": kwargs,
            "files": sorted(p.name for p in scratch.iterdir()),
            "writable": [
                os.access(p, os.W_OK)
                for p in (scratch / "bin", skills / "sc-adversarial-protocol")
            ],
            "grants": [
                p for p in skills.rglob("*.md") if "\nallowed-tools:" in p.read_text()
            ],
            "arch": sorted(
                p.relative_to(scratch).as_posix()
                for p in scratch.glob("src/**/*")
                if p.is_file()
            ),
        }
        for name, data in self.files.items():
            write(scratch / "report" / name, data)
        session = private / "projects/p/s"
        write(
            session / "main.jsonl",
            "".join(
                json.dumps(
                    {
                        "type": "assistant",
                        "message": {"content": [{"type": "tool_use", "input": t}]},
                    }
                )
                + "\n"
                for t in self.tools
            ),
        )
        for agent, _, _ in self.agents:
            seated = agent.startswith("a")
            text = runs.BRIEF_SENTENCE if seated else "check"
            write(
                session / f"subagents/agent-{agent}.jsonl",
                json.dumps({"type": "user", "message": {"content": text}}) + "\n",
            )
            write(
                session / f"subagents/agent-{agent}.meta.json",
                {"agentType": "reflect-reviewer" if seated else "evidence-validator"},
            )
        record = {
            "type": "result",
            "is_error": False,
            "modelUsage": {
                m: {"inputTokens": 1, "outputTokens": 2, "costUSD": 0.5}
                for m in self.used
            },
        }
        write(kwargs["output_file"], json.dumps(record) + "\n")
        self.order.append("child ran")


@pytest.fixture
def study(tmp_path):
    """A repository with a base commit and an evaluation folder inside it."""
    repo = tmp_path / "repo"
    for name in ("src/a.py", "src/masked.py", ".dev/n.md", "src/ground-truth.json"):
        write(repo / name, name)
    git = ["git", "-C", str(repo), "-c", "user.email=t@t", "-c", "user.name=t"]
    for args in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "base"]):
        subprocess.run([*git, *args], check=True)
    base = subprocess.run(
        [*git, "rev-parse", "HEAD"], check=True, capture_output=True, text=True
    ).stdout.strip()
    root = repo / ".dev/eval"
    for cid, mode, commit in (("C1", "pre", base), ("C2", "post", None)):
        write(
            root / f"cases/{cid}/case.json",
            {
                "args": {
                    "spec-panel": {"spec": "spec.md"},
                    "reflect": {"mode": mode, "spec": "spec.md"},
                },
                "base": commit,
                "masked_paths": ["src/masked.py"],
                "answer_sources": [".dev/answers"],
            },
        )
        write(root / f"cases/{cid}/input/spec.md", "a spec")
    (tmp_path / "home").mkdir()
    environ = {
        "HOME": str(tmp_path / "home"),
        "PATH": os.environ["PATH"],
        "GW_PROXY_UPSTREAM": "http://127.0.0.1:9",
        "ANTHROPIC_AUTH_TOKEN": SECRET,
        "ANTHROPIC_DEFAULT_OPUS_MODEL": "my-opus",
        "ANTHROPIC_DEFAULT_SONNET_MODEL": "my-sonnet",
        "ANTHROPIC_DEFAULT_HAIKU_MODEL": "my-haiku",
    }
    scratch = tmp_path / "scratch"

    def go(fake, caller="spec-panel", cid="C1", env_name=None, folder=None):
        def mkdtemp():
            path = folder or scratch
            path.mkdir()
            return str(path)

        deps = runs.Deps(
            open_proxy=fake.open_proxy,
            process_cls=fake.process_cls,
            environ=environ,
            mkdtemp=mkdtemp,
        )
        out = runs.run(root, caller, cid, 1, go.runs, env_name, deps)
        return json.loads((out / "run.json").read_text()), out

    go.environ = environ
    go.runs = repo / ".dev/eval/runs"
    return repo, root, go


@pytest.mark.parametrize(
    ("caller", "cid", "mode", "verdict"),
    [
        ("spec-panel", "C1", None, "fail"),
        ("reflect", "C1", "pre", "pass"),
        ("reflect", "C2", "post", "pass"),
    ],
)
def test_a_normal_run_is_valid(study, caller, cid, mode, verdict):
    _, _, go = study
    fake = Fake(caller, mode)
    record, folder = go(fake, caller, cid)
    assert record["valid"], record["reasons"]
    assert record["verdict"] == verdict and record["usd"] > 0
    assert (folder / record["report_path"]).is_file()
    assert not list(folder.rglob("*.jsonl"))
    assert fake.order == ["proxy started", "child ran", "proxy stopped"]
    assert not fake.seen["scratch"].exists()


def test_the_launch_is_closed(study):
    repo, root, go = study
    fake = Fake()
    header = "made-up-header-value"
    go.environ["ANTHROPIC_CUSTOM_HEADERS"] = f"X-Gate: {header}"
    fake.files["merged-report.md"] = f"{SECRET} {header}\nverdict: FAIL\n"
    _, folder = go(fake)
    seen = fake.seen
    scratch = seen["scratch"]
    assert seen["files"] == ["bin", "home", "report", "spec.md", "src"]
    assert seen["arch"] == ["src/a.py"]
    assert seen["writable"] == [False, False] and seen["grants"] == []
    assert seen["kwargs"]["reviewer_profile"] is True
    report = f"{scratch}/report"
    permissions = seen["settings"]["permissions"]
    assert permissions["allow"] == [
        "Agent",
        "Skill",
        "Read",
        "Grep",
        "Glob",
        f"Edit(/{report}/**)",
        f"Write(/{report}/**)",
        "Bash(superclaude review *)",
        "Bash(test *)",
        "Bash(sha256sum *)",
        f"Bash(mv {report}/REPORT.md.draft {report}/REPORT.md)",
        'Bash(uv run --no-project --no-sync python -I "'
        f'{scratch}/home/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py" *)',
    ]
    assert {f"Read(/{p}/**)" for p in (root, repo, go.runs)} <= set(permissions["deny"])
    env = seen["env"]
    assert env["ANTHROPIC_MODEL"] == "claude-sonnet-5-6"
    assert [
        env[f"ANTHROPIC_DEFAULT_{a}_MODEL"] for a in ("OPUS", "SONNET", "HAIKU")
    ] == ["claude-opus-5-6", "claude-sonnet-5-6", "claude-haiku-5-5"]
    copied = "".join(p.read_text() for p in folder.rglob("*") if p.is_file())
    assert "verdict: FAIL" in copied and SECRET not in copied and header not in copied


def test_an_out_folder_anywhere_is_denied_to_the_child(study, tmp_path):
    _, _, go = study
    go.runs = tmp_path / "elsewhere"
    fake = Fake()
    go(fake)
    assert f"Read(/{go.runs}/**)" in fake.seen["settings"]["permissions"]["deny"]


def test_gateway_keeps_the_parents_targets_and_reflect_refuses_it(study):
    _, _, go = study
    fake = Fake()
    go(fake, env_name="gateway")
    assert fake.seen["env"]["ANTHROPIC_DEFAULT_OPUS_MODEL"] == "my-opus"
    assert fake.seen["env"]["ANTHROPIC_DEFAULT_HAIKU_MODEL"] == "my-haiku"
    with pytest.raises(Exception, match="fixed to anthropic-only"):
        go(Fake("reflect", "pre"), "reflect", env_name="gateway")


def put(name, key, value):
    return lambda fake: fake.files[name].__setitem__(key, value)


def replace(name, text):
    return lambda fake: fake.files.__setitem__(name, text)


CONTRACT = "return-contract.yaml"


@pytest.mark.parametrize(
    ("caller", "cid", "mode", "change", "reason"),
    [
        ("spec-panel", "C1", None, lambda f: f.served.append("gpt-6.1-sol"), "substituted or unknown"),
        ("spec-panel", "C1", None, lambda f: f.served.clear() or f.agents.clear(), "no served model"),
        ("spec-panel", "C1", None, lambda f: f.files.pop("merged-report.md"), "no report"),
        ("spec-panel", "C1", None, lambda f: setattr(f, "code", 1), "crash: exit code 1"),
        ("spec-panel", "C1", None, lambda f: f.used.discard("claude-haiku-5-5"), "missing from modelUsage"),
        ("spec-panel", "C1", None, lambda f: f.tools.append({"file_path": ".dev/answers/x"}), "leak"),
        ("spec-panel", "C1", None, lambda f: f.agents.pop(1), "seat mismatch"),
        ("spec-panel", "C1", None, put("ledger.json", "rounds", []), "round 1 entry"),
        ("spec-panel", "C1", None, lambda f: f.files["ledger.json"]["rounds"][0]["reviewers"][0].update(block_ok=False), "findings block is invalid"),
        ("spec-panel", "C1", None, replace("merged-report.md", "verdict: PASS\nmore\n"), "verdict line"),
        ("reflect", "C1", "pre", put(CONTRACT, "telemetry", {"t2_engine_effective": "legacy"}), "fell back"),
        ("reflect", "C1", "pre", replace("panel/cards/reviewer-1.md", "## Findings block\n\n```findings-v2\n{"), "invalid findings block"),
        ("reflect", "C1", "pre", put("panel/manifest.json", "reviewers_complete", 1), "fewer reviewers completed"),
        ("reflect", "C1", "pre", put(CONTRACT, "merge_method", "single-reviewer-fallback"), "not adversarial"),
        ("reflect", "C2", "post", put(CONTRACT, "adversarial_unavailable", True), "not adversarial"),
        ("reflect", "C2", "post", put(CONTRACT, "tier_reached", 1), "tier 2"),
        ("reflect", "C2", "post", put(CONTRACT, "reviewer_cards", ["a"]), "two or more reviewers"),
    ],
)  # fmt: skip
def test_each_invalid_condition_is_named(study, caller, cid, mode, change, reason):
    _, _, go = study
    fake = Fake(caller, mode)
    change(fake)
    record, _ = go(fake, caller, cid)
    assert not record["valid"] and reason in " ".join(record["reasons"])


def test_an_agent_without_a_transcript_and_a_timeout(study, monkeypatch):
    _, _, go = study
    fake = Fake()
    opened = fake.open_proxy

    def with_stray(slot, **kwargs):
        handle = opened(slot, **kwargs)
        with kwargs["logfile"].open("a") as log:
            log.write("t AGENT asked=claude-haiku-5-5 agent=ghost served=x\n")
        return handle

    fake.open_proxy = with_stray
    monkeypatch.setattr(runs, "TIMEOUT_S", 0)
    record, _ = go(fake)
    assert "agent ghost has no transcript" in record["reasons"]
    assert "timeout" in record["reasons"]


def test_a_tier_request_is_served_by_its_own_list_only(study):
    _, _, go = study
    listed = panel.load_tiers()["aliases"]["tier1b"]["models"]
    other = next(m for m in listed if not m.startswith("claude-"))
    fake = Fake()
    fake.agents[-1] = ("v1", "claude-gw-tier1b[1m]", other)
    fake.used = {asked for _, asked, _ in fake.agents} | {"claude-sonnet-5-6"}
    record, _ = go(fake)
    assert record["valid"], record["reasons"]


@pytest.mark.parametrize(
    ("change", "reason"),
    [
        (lambda f: f.agents.__setitem__(1, ("a1", "claude-haiku-5-5", "claude-opus-5-6")), "outside the seats"),
        (lambda f: f.files.__setitem__("ledger.json", [1]), "unexpected shape"),
        (lambda f: f.tools.append({"prompt": "read .dev/answers/key"}), "leak"),
    ],
)  # fmt: skip
def test_a_bad_seat_shape_or_prompt_keeps_the_record(study, change, reason):
    _, _, go = study
    fake = Fake()
    change(fake)
    record, _ = go(fake)
    assert not record["valid"] and reason in " ".join(record["reasons"])
    assert record["calls"] and record["served"]


def test_the_dev_submodule_does_not_hide_the_repository(tmp_path):
    git = [
        "git",
        "-c",
        "user.email=t@t",
        "-c",
        "user.name=t",
        "-c",
        "protocol.file.allow=always",
    ]
    inner, outer = tmp_path / "records", tmp_path / "code"
    for folder in (inner, outer):
        write(folder / "f", "x")
        for args in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "c"]):
            subprocess.run([*git, "-C", str(folder), *args], check=True)
    subprocess.run(
        [*git, "-C", str(outer), "submodule", "add", "-q", str(inner), ".dev"],
        check=True,
    )
    assert runs.main_repo(outer / ".dev") == outer.resolve() == runs.main_repo(outer)


def test_seat_rules():
    classes = {
        "claude-sonnet-5-6": "sonnet",
        "claude-haiku-5-5": "haiku",
        "gpt-6.1-sol": "gpt",
    }
    entries = ["claude-gw-tier1b", "haiku"]
    problems, notes = runs._seats_by_family(SEATS, entries, classes)
    assert problems == [] and "unknown" in notes[0]
    problems, _ = runs._seats_by_family([*SEATS, "gpt-6.1-sol"], entries, classes)
    assert "family gpt" in problems[0]
    assert runs._seats_by_model([*SEATS, "claude-haiku-5-5"], SEATS) == []
    assert runs._seats_by_family([SEATS[0], SEATS[0]], entries, classes)[0] == []


def test_refusals_before_any_process(study):
    repo, root, go = study
    write(root / "freeze.json", {"files": {"keys/x.json": "0"}})
    fake = Fake()
    with pytest.raises(Exception, match="frozen folder differs"):
        go(fake)
    (root / "freeze.json").unlink()
    with pytest.raises(Exception, match="inside the repository"):
        go(fake, folder=repo / "s")
    assert fake.order == [] and not (repo / "s").exists()


# ---------------------------------------------------------------- score

KEY = [
    {"id": "D01", "blocking": True, "text": "one", "quote": "q"},
    {"id": "D02", "blocking": True, "text": "two", "quote": "q"},
    {"id": "D03", "blocking": False, "text": "three", "quote": "q"},
]
JUDGE, SECOND = "claude-opus-5-6", "claude-opus-5-6"


class FakeJudge:
    """Row L1 matches D01 and D03, row L2 matches nothing and is not real."""

    def __init__(self, served=None, text=None, second_matches=None):
        self.served, self.text, self.second = served, text, second_matches
        self.prompts = []

    def __call__(self, model, prompt, deps):
        self.prompts.append(prompt)
        served = self.served or [model]
        if self.text:
            return self.text, served
        if "You check review findings" in prompt:
            return json.dumps({"findings": [{"id": "L2", "grade": "not real"}]}), served
        first = ["D01", "D03"]
        if (
            self.second is not None
            and sum("You grade one" in p for p in self.prompts) > 4
        ):
            first = self.second
        rows = [
            {"id": "L1", "blocking": True, "matches": first},
            {"id": "L2", "blocking": True, "matches": []},
        ]
        return "```json\n" + json.dumps({"findings": rows}) + "\n```", served


@pytest.fixture()
def scored(study, tmp_path):
    """A frozen folder with four planned runs of one case."""
    repo, root, _ = study
    base = json.loads((root / "cases/C1/case.json").read_text())["base"]
    write(root / "keys/C1.json", json.dumps({"case": "C1", "items": KEY}))
    order = [{"caller": "spec-panel", "case": "C1", "rep": n} for n in (1, 2, 3, 4)]
    records = tmp_path / "records"
    for n in (1, 2, 3, 4):
        folder = records / f"spec-panel/C1/rep{n}"
        record = {
            "rep": n,
            "valid": True,
            "verdict": "pass" if n == 1 else "fail",
            "seats": ["claude-haiku-5-5"],
            "models": {"m": {"input": 10, "output": 5}},
            "usd": 1.0,
            "seconds": 2.0,
        }
        write(folder / "run.json", json.dumps(record))
        rows = [
            {
                "lid": "L1",
                "blocking": True,
                "claim": "see src/a.py and src/gone.py",
                "anchor": "a",
            },
            {
                "lid": "L2",
                "blocking": True,
                "claim": "c",
                "anchor": "spec.md",
                "location": "src/masked.py:3",
            },
        ]
        write(folder / "report/ledger.json", json.dumps({"rows": rows}))
    write(root / "freeze.json", json.dumps({"order": order}))
    return repo, root, records, base


def run_score(scored, out, judge=None, replies=None, **kwargs):
    from superclaude.cli.review.caller_eval import score as scoring

    _, root, records, _ = scored
    return scoring.score(
        root,
        records,
        kwargs.get("model", JUDGE),
        SECOND,
        out,
        replies,
        call=judge or FakeJudge(),
    )


@pytest.fixture()
def unchanged(monkeypatch):
    monkeypatch.setattr(cases, "check_frozen", lambda root, package=None: [])


def test_score_figures_and_replay(scored, unchanged, tmp_path):
    judge = FakeJudge()
    result = run_score(scored, tmp_path / "one", judge)
    entry = result["callers"]["spec-panel"]["cases"]["C1"]
    assert entry["blocking_recall"]["mean"] == 0.5
    assert entry["all_defect_recall"]["mean"] == pytest.approx(2 / 3)
    assert entry["precision"]["mean"] == 0.5
    assert entry["false_pass"]["mean"] == 0.25
    assert entry["tokens"]["mean"] == 15
    assert entry["detectable_change"] == {"defects": 0.0, "n": 4}
    assert not result["incomplete"] and result["second_judged"] == 1
    assert result["callers"]["spec-panel"]["blocking_recall"]["interval"] == (0.5, 0.5)

    def never(*args):
        raise AssertionError("a model was called")

    run_score(scored, tmp_path / "two", never, replies=tmp_path / "one/judge-replies")
    for name in ("score.json", "score.md"):
        assert (tmp_path / "one" / name).read_bytes() == (
            tmp_path / "two" / name
        ).read_bytes()


def test_the_judge_gets_base_files_only(scored, unchanged, tmp_path):
    repo = scored[0]
    (repo / "src/a.py").write_text("today", encoding="utf-8")
    judge = FakeJudge()
    run_score(scored, tmp_path / "out", judge)
    prompt = judge.prompts[0]
    assert "#### src/a.py\n\nsrc/a.py" in prompt and "today" not in prompt
    assert "#### src/gone.py: not available" in prompt
    assert "#### src/masked.py: not available" in prompt
    assert "#### spec.md: not available" not in prompt


def test_cited_full_paths_are_read_only_from_the_base_commit(scored, monkeypatch):
    from superclaude.cli.review.caller_eval import score as scoring

    repo, root, _, base = scored
    (repo / "src/a.py").write_text("today", encoding="utf-8")
    case = {"base": base, "masked_paths": ["src/masked.py"]}
    asked = []
    real = cases._git

    def spy(where, *args):
        asked.append(args[-1].split(":", 1)[1])
        return real(where, *args)

    monkeypatch.setattr(cases, "_git", spy)
    run = Path(tempfile.gettempdir()).resolve() / "caller-eval-ab"
    outside = [
        f"{repo}/src/a.py",
        f"{root}/keys/C1.json",
        "/home/x/code/src/a.py",
        f"{run}/../caller-eval-ab/src/a.py",
        "src/../src/a.py",
    ]
    hidden = [f"{run}/.dev/n.md", f"{run}/src/masked.py"]
    # a missing file under the run folder whose name exists at the root of the commit
    missing = f"{run}/src/foo/a.py"
    given = scoring.cited_files(
        [f"{run}/src/a.py:3 {run}/spec.md spec.md {missing}", *outside, *hidden],
        {"spec.md"},
        repo,
        case,
    )
    assert "#### src/a.py\n\nsrc/a.py" in given and "today" not in given
    for path in outside:
        assert f"#### {path}: not available" in given
    for name in (".dev/n.md", "src/masked.py", "src/foo/a.py"):
        assert f"#### {name}: not available" in given
    assert "spec.md" not in given
    assert asked == ["src/a.py", "src/foo/a.py"]


def test_spread_and_nothing_to_divide_by():
    from superclaude.cli.review.caller_eval import score as scoring

    assert round(scoring.detectable(1.5, 4), 1) == 2.6
    record = {"rep": 1, "valid": True, "verdict": "pass"}
    empty = scoring.run_figures(record, [], [])
    assert all(empty[m] is None for m in scoring.MEASURES)
    minor = scoring.run_figures(record, [KEY[2]], [])
    assert minor["all_defect_recall"] == 0
    assert minor["blocking_recall"] is None and minor["false_pass"] is None
    assert scoring._shown(None) == "not applicable"


@pytest.mark.parametrize(
    ("judge", "model", "reason"),
    [
        (FakeJudge(text="no json here"), JUDGE, "rep1__match: the judge reply does not parse"),
        (FakeJudge(served=["claude-haiku-5-5"]), JUDGE, "rep1__match: a substituted judge"),
        (FakeJudge(), "claude-haiku-5-5", "rep1: judge claude-haiku-5-5 is of a reviewer"),
        (FakeJudge(), "made-up-model", "of no known family"),
        (FakeJudge(second_matches=["D02"]), JUDGE, "the judges differ on 1 of 1"),
    ],
)  # fmt: skip
def test_score_stops(scored, unchanged, tmp_path, judge, model, reason):
    with pytest.raises(Exception, match=reason):
        run_score(scored, tmp_path / "out", judge, model=model)


def test_score_refuses_a_changed_freeze_and_lists_missing_runs(
    scored, tmp_path, monkeypatch
):
    with monkeypatch.context() as patch:
        patch.setattr(cases, "check_frozen", lambda root, package=None: ["changed: x"])
        with pytest.raises(Exception, match="changed: x"):
            run_score(scored, tmp_path / "out")
    monkeypatch.setattr(cases, "check_frozen", lambda root, package=None: [])
    (scored[2] / "spec-panel/C1/rep4/run.json").unlink()
    result = run_score(scored, tmp_path / "out")
    assert result["incomplete"] and result["missing"] == ["spec-panel__C1__rep4"]


def test_the_judge_call_has_no_tools(study):
    from superclaude.cli.review.caller_eval import score as scoring

    _, _, go = study
    fake = Fake()
    seen = {}

    class Child:
        def __init__(self, **kwargs):
            seen.update(kwargs)
            self.out, self.log = (
                kwargs["output_file"],
                kwargs["env_vars"]["GW_PROXY_LOGFILE"],
            )

        def start(self):
            write(self.out, json.dumps({"type": "result", "result": "{}"}))
            write(Path(self.log), "")

        def wait(self):
            return 0

    scratch = go.runs.parent / "judge"
    deps = runs.Deps(
        open_proxy=fake.open_proxy,
        process_cls=Child,
        environ=go.environ,
        mkdtemp=lambda: str(scratch),
    )
    assert scoring.call_judge(JUDGE, "text", deps) == ("{}", [])
    assert seen["extra_args"][-3:] == ["--tools", "", "--strict-mcp-config"]
    assert seen["model"] == JUDGE and seen["reviewer_profile"] is True
    assert not scratch.exists()
