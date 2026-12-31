"""Cases, freeze, runner and scorer of the review evaluation (issue 1115, part 1b). No model, no network."""

from __future__ import annotations

import io
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

import click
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


def resolved(caller, env):
    """The panel the packaged template gives, as the session's resolution file holds it."""
    return panel.resolve(
        panel.packaged_panel("wonsol"),
        panel.load_tiers(),
        env,
        "t",
        "first",
        strict_distinct=caller == "reflect",
    )


def files_of(caller, mode, env="anthropic-only"):
    """The report files of one normal run, shaped like the recorded ones (artifacts/walk.md)."""
    resolution = resolved(caller, env)
    if caller == "spec-panel":
        return {
            "resolution.json": resolution,
            "ledger.json": {
                "rounds": [
                    {
                        "reviewers": [
                            {"reviewer_id": r["reviewer_id"], "block_ok": True}
                            for r in resolution["reviewers"]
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

    def __init__(self, caller="spec-panel", mode=None, env="anthropic-only"):
        self.files = files_of(caller, mode, env)
        seats = [r["model"] for r in resolved(caller, env)["reviewers"]]
        served = seats if mode != "post" else ["claude-haiku-5-5", "claude-opus-5-6"]
        self.agents = [(f"a{i}", m, m) for i, m in enumerate(served)]
        self.agents.append(("v1", "claude-gw-tier1b[1m]", "claude-sonnet-5-6"))
        self.served = ["claude-sonnet-5-6"]
        self.used = {m for _, m, _ in self.agents} | {"claude-sonnet-5-6"}
        self.tools, self.code, self.order, self.seen = [], 0, [], {}
        self.denials = []
        self.brief = None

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
            told = self.brief and self.brief.format(report=scratch / "report")
            text = (told or runs.BRIEF_SENTENCE) if seated else "check"
            if seated and not told:
                brief = scratch / f"report/reviewer-briefs/{agent}.md"
                write(brief, f"brief of {agent}\n")
                text += f" Read {brief}."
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
            "permission_denials": self.denials,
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
        f"Read(/{scratch}/**)",
        f"Edit(/{report}/**)",
        f"Write(/{report}/**)",
    ]
    (hook,) = seen["settings"]["hooks"]["PreToolUse"]
    assert (
        hook["matcher"] == "Bash"
        and f"{scratch}/bin/guard.py" in hook["hooks"][0]["command"]
    )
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
            return json.dumps(
                {"findings": [{"id": "t:F2", "grade": "not real"}]}
            ), served
        first = ["D01", "D03"]
        if (
            self.second is not None
            and sum("You grade one" in p for p in self.prompts) > 4
        ):
            first = self.second
        rows = [
            {"id": "t:F1", "blocking": True, "matches": first},
            {"id": "t:F2", "blocking": True, "matches": []},
        ]
        return "```json\n" + json.dumps({"findings": rows}) + "\n```", served


def ledger(report, rows):
    """A one-reviewer ledger and its report: row `L1` holds member `t:F1`, and so on."""
    findings, out = [], []
    for n, (lid, (claim, anchor)) in enumerate(rows.items(), 1):
        findings.append(
            {"id": f"F{n}", "severity": "MAJOR", "blocking": True, "category": "contradiction",
             "anchor": f"{anchor} quoted text", "refs": [], "claim": claim}
        )  # fmt: skip
        member = {"round": 1, "reviewer_id": "t", "fid": f"F{n}", "blocking": True}
        out.append({"lid": lid, "blocking": True, "members": [member]})
    block = "\n".join(json.dumps(f) for f in findings)
    write(report / "r.md", f"## Findings block\n\n```findings-v1\n{block}\n```\n")
    reviewers = [{"reviewer_id": "t", "report": "/tmp/x/r.md"}]
    write(
        report / "ledger.json",
        json.dumps({"rounds": [{"n": 1, "reviewers": reviewers}], "rows": out}),
    )


def stamp(records, root):
    digest = cases.sha((root / "freeze.json").read_bytes())
    for path in records.rglob("run.json"):
        path.write_text(json.dumps({**json.loads(path.read_text()), "freeze": digest}))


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
        ledger(
            folder / "report",
            {
                "L1": ("see src/a.py and src/gone.py", "a"),
                "L2": ("c src/masked.py", "spec.md"),
            },
        )
    write(root / "freeze.json", json.dumps({"order": order}))
    stamp(records, root)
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
    run = Path("/another/temporary/folder") / "caller-eval-ab12cd_9"
    outside = [
        f"{repo}/src/a.py",
        f"{root}/keys/C1.json",
        "/home/x/code/src/a.py",
        f"{run}/../caller-eval-ab12cd_9/src/a.py",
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


# ---------------------------------------------------------------- what the two trials showed

FIXTURES = Path(__file__).parent / "fixtures"
TRIAL = Path(__file__).parent / "fixtures/caller_eval_trial_sd1"


def test_every_member_of_a_trial_row_reaches_the_judge(tmp_path):
    from superclaude.cli.review.caller_eval import score as scoring

    shutil.copytree(TRIAL, tmp_path / "report")
    ledger_file = json.loads((TRIAL / "ledger.json").read_text())
    found, _ = scoring.report_findings(tmp_path, "spec-panel")
    second = [f for f in found if f["row"] == "L2"]
    assert len(second) == 19 == len(ledger_file["rows"][1]["members"])
    assert len({f["claim"] for f in second}) == 19
    assert len(found) == sum(len(r["members"]) for r in ledger_file["rows"])
    assert {f["blocking"] for f in second} == {True, False}


def finding(fid, matches=(), row=None, **more):
    return {"id": fid, "blocking": True, "matches": list(matches), "row": row, **more}


def test_precision_counts_one_wrong_finding_once_and_setup_apart():
    from superclaude.cli.review.caller_eval import score as scoring

    found = [
        finding("a", ["D01"], "L1"),
        finding("b", ["D01"], "L1"),
        finding("c", row="L2", grade="not real", same_as="c"),
        finding("d", row="L2", grade="not real", same_as="c"),
        finding("e", row="L2", grade="real", same_as="e"),
        finding("f", row="L3", grade="setup", same_as="f"),
    ]
    record = {"rep": 1, "valid": True, "verdict": "fail"}
    row = scoring.run_figures(record, KEY, found)
    assert row["precision"] == pytest.approx(2 / 3)
    assert row["setup"] == ["f"] and row["new"] == ["e"] and row["false_pass"] == 0
    only = scoring.run_figures(record, KEY, [found[-1]])
    assert only["precision"] is None and only["false_pass"] == 1


def test_the_second_trial_judges_agree_on_every_figure():
    from superclaude.cli.review.caller_eval import score as scoring

    first, second = (
        scoring.parse_reply(json.loads((TRIAL / f"judge-{n}.json").read_text())["text"])
        for n in ("first", "second")
    )
    assert scoring.finding_notes("r", first, second)
    assert scoring.figure_sets(first) == scoring.figure_sets(second)
    loose = [dict(f) for f in second]
    next(f for f in loose if f["id"] == "t5a-1:F6")["matches"] = []
    assert scoring.figure_sets(first) != scoring.figure_sets(loose)


def test_a_match_on_another_finding_is_listed_and_does_not_stop():
    from superclaude.cli.review.caller_eval import score as scoring

    one = [finding("a", ["D01"]), finding("b", ["D02"])]
    other = [finding("a", ["D02"]), finding("b", ["D01"])]
    assert scoring.figure_sets(one) == scoring.figure_sets(other)
    assert scoring.finding_notes("r", one, other)


def blind_item(removed, row):
    return {
        "name": "n",
        "key": KEY,
        "findings": [
            {"id": "F1", "row": row, "blocking": True},
            {"id": "F2", "row": row, "blocking": True},
        ],
        "files": "",
        "removed": removed,
    }


class Replies:
    def __init__(self, grades):
        self.grades = grades

    def ask(self, name, text, check):
        if name.endswith("match"):
            found = [{"id": i, "blocking": True, "matches": []} for i in ("F1", "F2")]
        else:
            found = [dict(g) for g in self.grades]
        check(found)
        return found


def test_same_as_without_rows_is_ignored_and_setup_needs_a_removed_path():
    from superclaude.cli.review.caller_eval import score as scoring

    stray = [
        {"id": "F1", "grade": "real"},
        {"id": "F2", "grade": "real", "same_as": "F1"},
    ]
    report = {**blind_item("nothing", None), "findings": "a report"}
    found = scoring.grade_run(report, Replies(stray), "", "")
    assert [f["same_as"] for f in found] == ["F1", "F2"]
    setup = [{"id": "F1", "grade": "setup"}, {"id": "F2", "grade": "real"}]
    with pytest.raises(ValueError, match="nothing was removed"):
        scoring.grade_run(blind_item("nothing", "L1"), Replies(setup), "", "")
    assert (
        scoring.grade_run(blind_item("- .dev/", "L1"), Replies(setup), "", "")[0][
            "grade"
        ]
        == "setup"
    )


def test_the_one_known_served_name_is_accepted(tmp_path):
    from superclaude.cli.review.caller_eval import score as scoring

    def ask(model, served):
        def call(*args):
            return '{"findings": []}', [served]

        scoring.Judge(model, tmp_path, None, call, None).ask("n", "t", lambda f: None)
        return json.loads((tmp_path / "n.json").read_text())["served"]

    assert ask("grok-4.7", "grok-4.7-build") == ["grok-4.7-build"]
    for model, served in (
        ("grok-4.7", "grok-4.7-mini"),
        ("qwen4-max", "qwen4-max-build"),
    ):
        with pytest.raises(Exception, match="substituted"):
            ask(model, served)


def test_the_judge_is_told_what_the_runner_removed(scored, unchanged, tmp_path):
    judge = FakeJudge()
    run_score(scored, tmp_path / "out", judge)
    for prompt in judge.prompts[:2]:
        assert "- .dev/" in prompt and "- src/masked.py" in prompt


def test_runs_of_another_freeze_are_named(scored, unchanged, tmp_path):
    record = scored[2] / "spec-panel/C1/rep3/run.json"
    record.write_text(json.dumps({**json.loads(record.read_text()), "freeze": "0"}))
    with pytest.raises(
        Exception, match="not made under this freeze:\nspec-panel__C1__rep3"
    ):
        run_score(scored, tmp_path / "out")


@pytest.mark.parametrize(
    ("key", "value"),
    [("order", []), ("repeats", {}), ("run_model", "other"), ("seed", 1)],
)
def test_an_edited_plan_in_the_freeze_is_named(built, key, value):
    out, package = built
    path = cases.freeze(out, package)
    path.write_text(json.dumps({**json.loads(path.read_text()), key: value}))
    assert cases.check_frozen(out, package) == [f"changed: freeze.json {key}"]


def test_a_record_names_the_freeze_the_denied_input_and_each_agent_type(
    study, monkeypatch
):
    _, root, go = study
    write(root / "freeze.json", "{}")
    monkeypatch.setattr(cases, "check_frozen", lambda root, package=None: [])
    fake = Fake()
    command = f"echo {SECRET} " + "x" * 400
    fake.denials = [{"tool_name": "Bash", "tool_input": {"command": command}}]
    record, folder = go(fake)
    assert record["freeze"] == cases.sha(b"{}")
    (denied,) = record["denied_calls"]
    assert denied["tool"] == "Bash" and len(denied["input"]) == 300
    assert SECRET not in (folder / "run.json").read_text()
    assert all("type" in c for c in record["calls"])


def test_a_quoted_credential_in_a_denied_input_is_removed():
    value = "made-up-" + "0123456789"
    body = {"command": "curl -d '" + json.dumps({"token": value}) + "'"}
    assert value not in runs._cut_input(body, [])


def test_the_child_gets_no_other_parent_variable(study, monkeypatch):
    _, _, go = study
    value = "made-up-parent-value-123"
    go.environ["SOME_SERVICE_TOKEN"] = value
    go.environ["LC_ALL"] = "C.UTF-8"
    fake = Fake()
    go(fake)
    env = fake.seen["env"]
    assert "SOME_SERVICE_TOKEN" not in env and value not in env.values()
    assert env["LC_ALL"] == "C.UTF-8" and env["SUPERCLAUDE_REVIEW_TIERS"].endswith(
        "review-tiers.json"
    )
    monkeypatch.setenv("SOME_SERVICE_TOKEN", value)
    process = object.__new__(runs._only_given(runs.ClaudeProcess))
    assert process.build_env(env_vars={"A": "1"}) == {"A": "1"}


def test_reading_is_allowed_under_the_scratch_folder_only(tmp_path):
    rules = runs.permissions(tmp_path, [Path("/closed")])
    assert f"Read(//{str(tmp_path).lstrip('/')}/**)" in rules["allow"]
    assert not {"Read", "Grep", "Glob"} & set(rules["allow"])
    assert rules["deny"] == ["Monitor", "Read(//closed/**)"]


def test_the_child_resolves_seats_from_the_launchers_tier_file(
    study, monkeypatch, tmp_path
):
    _, _, go = study
    packaged = Path(panel.__file__).parent / "data/review-tiers.default.json"
    override = tmp_path / "tiers.json"
    override.write_text(packaged.read_text() + "\n\n", encoding="utf-8")
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_TIERS", str(override))
    seen = {}
    fake = Fake()
    ran = fake.ran

    def watch(kwargs):
        seen["tiers"] = Path(kwargs["env_vars"]["SUPERCLAUDE_REVIEW_TIERS"]).read_text()
        ran(kwargs)

    fake.ran = watch
    go(fake)
    assert seen["tiers"] == override.read_text()


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("ANTHROPIC_API_KEY", "k9q"),
        ("ANTHROPIC_AUTH_TOKEN", "k9q"),
        ("ANTHROPIC_CUSTOM_HEADERS", "x-a: 1\nAuthorization: Bearer k9q"),
    ],
)
def test_a_short_credential_starts_nothing_and_is_not_named(study, name, value):
    from superclaude.cli.review.caller_eval import score as scoring

    _, _, go = study
    go.environ[name] = value
    fake = Fake()
    with pytest.raises(Exception, match=f"{name} holds a credential") as stopped:
        go(fake)
    assert "k9q" not in str(stopped.value) and fake.order == []
    deps = runs.Deps(open_proxy=fake.open_proxy, environ=go.environ)
    with pytest.raises(Exception, match=name):
        scoring.call_judge(JUDGE, "text", deps)
    assert fake.order == []


def test_unset_empty_and_harmless_short_values_do_not_refuse():
    runs.refuse_short(
        {
            "ANTHROPIC_API_KEY": "",
            "ANTHROPIC_CUSTOM_HEADERS": "x-priority: 1\nx-api-key: ",
        }
    )
    token = "made-up-bearer-value"
    found = runs.secrets_of(
        {"ANTHROPIC_CUSTOM_HEADERS": f"Authorization: Bearer {token}"}
    )
    assert token in found and "1" not in found


def test_a_saved_reply_to_another_prompt_is_refused(tmp_path):
    from superclaude.cli.review.caller_eval import score as scoring

    def call(*args):
        return '{"findings": []}', [JUDGE]

    out = tmp_path / "out"
    out.mkdir()
    scoring.Judge(JUDGE, tmp_path, None, call, None).ask(
        "n", "old text", lambda f: None
    )
    again = scoring.Judge(JUDGE, out, tmp_path, None, None)
    assert again.ask("n", "old text", lambda f: None) == []
    with pytest.raises(Exception, match="answered another prompt"):
        again.ask("n", "new text", lambda f: None)


def test_a_reviewer_answered_by_two_models_is_invalid(study):
    _, _, go = study
    fake = Fake()
    agent, asked, served = fake.agents[0]
    fake.agents.insert(0, (agent, asked, SEATS[1]))
    record, _ = go(fake)
    assert not record["valid"]
    assert any(
        f"reviewer agent {agent} was answered by" in r for r in record["reasons"]
    )


def test_a_long_cookie_with_a_short_last_word_does_not_refuse():
    env = {"ANTHROPIC_CUSTOM_HEADERS": "Cookie: session=abcdefghij; v=1"}
    runs.refuse_short(env)
    assert "abcdefghij" in runs.secrets_of(env) and "1" not in runs.secrets_of(env)


def test_a_key_behind_another_scheme_word_is_removed_and_a_flag_difference_is_listed():
    from superclaude.cli.review.caller_eval import score as scoring

    env = {"ANTHROPIC_CUSTOM_HEADERS": "Authorization: ApiKey made-up-key-value"}
    assert "made-up-key-value" in runs.secrets_of(env)
    one = [finding("a", ["D01"])]
    other = [{**finding("a", ["D01"]), "blocking": False}]
    assert scoring.finding_notes("r", one, other)


# ---------------------------------------------------------------- what the third trials showed


def guard(tmp_path, *args):
    """Run the written launcher from its scratch folder; "" means the guard let the call through."""
    scratch = tmp_path / "scratch"
    scratch.mkdir(exist_ok=True)
    launcher = tmp_path / "superclaude"
    launcher.write_text(
        runs.launcher_text(scratch).split("from superclaude.cli.main")[0],
        encoding="utf-8",
    )
    done = subprocess.run(
        [sys.executable, str(launcher), *args],
        cwd=scratch,
        env={**os.environ, "HOME": str(scratch / "home")},
        capture_output=True,
        text=True,
    )
    assert (done.returncode == 0) == (done.stderr == "")
    return done.stderr


def test_the_launcher_passes_the_review_calls(tmp_path):
    s = str(tmp_path / "scratch")
    for call in (
        [
            "review",
            "panel",
            "resolve",
            "--run-id",
            "t-1",
            "--env",
            "gateway",
            "--out",
            f"{s}/report/r.json",
        ],
        ["review", "panel", "validate", "@anthropic"],
        [
            "review",
            "ledger",
            "--doc",
            "spec.md",
            "--report",
            "t5a=report/r.md",
            "--out",
            "report/ledger.json",
        ],
        [
            "review",
            "merge",
            f"{s}/report/a.md",
            "report/b.md",
            f"--out={s}/report/m.md",
        ],
        [
            "review",
            "manifest",
            "advance",
            "--report-draft",
            f"{s}/report/REPORT.md.draft",
        ],
        ["review", "cluster", "--cards", "report/cards", "--note", "PASS/FAIL"],
        ["review", "safety-scan", "~/.claude/notes.md"],
        # as typed in the trial records
        [
            "review",
            "panel",
            "resolve",
            "--template",
            "@wonsol",
            "--run-id",
            "reflect-pre-ccsession-20261230",
            "--kind",
            "first",
            "--env",
            "anthropic-only",
            "--strict-distinct",
        ],
        ["review", "manifest", "init", "--out", "report/panel/manifest.json"],
        ["review", "merge", "--help"],
    ):
        assert guard(tmp_path, *call) == "", call


@pytest.mark.parametrize(
    "arg",
    [
        "/proc/self/environ",
        "../outside.md",
        "report/../../outside.md",
        "--doc=/etc/hosts",
        "--report=t=/etc/hosts",
        "-o/etc/hosts",
        " /etc/hosts",
        "report/a.md,/etc/hosts",
        "way-out/hosts",
        "~/../../x",
    ],
)
def test_the_launcher_refuses_a_path_outside_its_folder(tmp_path, arg):
    (tmp_path / "scratch").mkdir()
    (tmp_path / "scratch/way-out").symlink_to("/etc")
    assert "points outside the review's folder" in guard(
        tmp_path, "review", "safety-scan", arg
    )


@pytest.mark.parametrize(
    "header",
    ["Authorization: ApiKey abc", "Authorization: Whatever abc", "x-api-key: abc"],
)
def test_a_short_credential_behind_any_word_is_refused(header):
    with pytest.raises(Exception, match="shorter than 8"):
        runs.refuse_short({"ANTHROPIC_CUSTOM_HEADERS": header})


def test_a_tier_request_served_by_an_allowed_model_of_another_tier_is_invalid(study):
    _, _, go = study
    fake = Fake()
    fake.agents[-1] = ("v1", "claude-gw-tier1b[1m]", "claude-haiku-5-5")
    record, _ = go(fake)
    assert not record["valid"]
    assert any("substituted tier request" in r for r in record["reasons"])


@pytest.mark.parametrize(
    ("card", "valid", "noted"),
    [("reviewer: 1\nmodel_class: {}\n", True, False), ("reviewer: 1\n", True, True)],
)
def test_seats_come_from_the_cards_when_the_contract_names_none(
    study, card, valid, noted
):
    _, _, go = study
    fake = Fake("reflect", "post")
    contract = fake.files["return-contract.yaml"]
    del contract["reviewer_models"]
    contract["reviewer_cards"] = [
        f"/gone/reviewer-cards/reviewer-{n}-card.yaml" for n in (1, 2)
    ]
    for n, model in ((1, "haiku"), (2, "opus")):
        fake.files[f"reviewer-cards/reviewer-{n}-card.yaml"] = card.format(model)
    record, _ = go(fake, "reflect", "C2")
    assert record["valid"] is valid, record["reasons"]
    assert "reviewer_models missing from the contract" in record["reasons"]
    assert any("seat check unknown" in r for r in record["reasons"]) is noted


def test_a_diff_that_does_not_undo_stops_the_build(tmp_path):
    good = "--- a/a.txt\n+++ b/a.txt\n@@ -1 +1 @@\n-old\n+new\n"
    cases._check_patches("C", {"a.txt": b"new\n", "diff.patch": good.encode()})
    with pytest.raises(Exception, match="does not undo"):
        cases._check_patches("C", {"a.txt": b"other\n", "diff.patch": good.encode()})
    with pytest.raises(Exception, match="does not undo"):
        cases._check_patches(
            "C", {"a.txt": b"new\n", "diff.patch": b"@@ -1 +1 @@\n-old\n+new\n"}
        )


REAL = Path(__file__).parents[2] / ".dev/eval-workspaces/review-callers/authored"


@pytest.mark.skipif(
    not REAL.is_dir(), reason="the records repository is not checked out"
)
@pytest.mark.parametrize("cid", ["post-small-diff-clean", "post-large-diff-mixed"])
def test_the_real_finished_work_cases_hold_real_patches(cid, tmp_path):
    folder = REAL / cid / "input"
    files = {
        p.relative_to(folder).as_posix(): p.read_bytes()
        for p in folder.rglob("*")
        if p.is_file()
    }
    assert "diff.patch" in files
    cases._check_patches(cid, files)


def test_the_launcher_refuses_a_file_list(tmp_path):
    for args in (["--files", "list.tsv"], ["--new-files=list.tsv"]):
        assert "is not available" in guard(tmp_path, "review", "merge", *args)


# ---------------------------------------------------------------- what the fourth trials showed


def test_a_reviewer_told_the_brief_by_a_file_is_counted(study):
    _, _, go = study
    fake = Fake()
    fake.files["brief.md"] = (TRIAL / "brief.md").read_text()
    fake.brief = "Read {report}/brief.md and follow it."
    record, _ = go(fake)
    assert record["valid"], record["reasons"]


def test_only_a_file_of_the_run_that_holds_the_sentence_counts(tmp_path):
    scratch = tmp_path / "scratch"
    write(scratch / "report/brief.md", runs.BRIEF_SENTENCE)
    write(scratch / "report/other.md", "nothing")
    write(tmp_path / "outside.md", runs.BRIEF_SENTENCE)
    for prompt in (
        f"Read {scratch}/report/brief.md.",
        "Follow report/brief.md",
        runs.BRIEF_SENTENCE,
    ):
        assert runs._holds_brief(prompt, scratch), prompt
    for prompt in (
        "Read report/other.md",
        f"Read {tmp_path}/outside.md",
        "../outside.md",
        "judge the report",
    ):
        assert not runs._holds_brief(prompt, scratch), prompt


def test_reports_in_a_subfolder_are_read_from_the_same_subfolder(tmp_path):
    from superclaude.cli.review.caller_eval import score as scoring

    report = tmp_path / "report"
    ledger(report, {"L1": ("in the subfolder", "a")})
    (report / "reviewers").mkdir()
    (report / "r.md").rename(report / "reviewers/r.md")
    write(report / "r.md", "another report of the same name")
    path = report / "ledger.json"
    data = json.loads(path.read_text())
    data["rounds"][0]["reviewers"][0]["report"] = (
        "/tmp/caller-eval-ab12cd_9/report/reviewers/r.md"
    )
    write(path, json.dumps(data))
    found, _ = scoring.report_findings(tmp_path, "spec-panel")
    assert found[0]["claim"] == "in the subfolder"


# ---------------------------------------------------------------- the Bash hook

SCRIPT = "home/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py"


@pytest.fixture
def run_folder(tmp_path):
    """A run's folder with the hook, the launcher and the scoring script in place."""
    root = (tmp_path / "scratch").resolve()
    for name in ("bin/superclaude", SCRIPT, "report/REPORT.md.draft", "report/a.md"):
        write(root / name, "x")
    (root / "bin/superclaude").chmod(0o755)
    shutil.copyfile(
        Path(runs.__file__).with_name("bash_guard.py"), root / "bin/guard.py"
    )
    write(tmp_path / "other/validate_scoring.py", "x")
    (root / "report/out").symlink_to("/etc")
    (root / "report/script.py").symlink_to(tmp_path / "other/validate_scoring.py")
    return root


def ask(root, command, cwd=None):
    """What the hook answers: the command to run instead, or None."""
    event = {
        "tool_name": "Bash",
        "tool_input": {"command": command},
        "cwd": str(cwd or root),
    }
    done = subprocess.run(
        [sys.executable, "-I", "-B", str(root / "bin/guard.py")],
        input=json.dumps(event),
        capture_output=True,
        text=True,
        env={"PATH": f"{root}/bin:/usr/bin:/bin", "HOME": str(root / "home")},
        check=True,
    )
    answer = json.loads(done.stdout)["hookSpecificOutput"]
    assert answer["hookEventName"] == "PreToolUse"
    if answer["permissionDecision"] == "deny":
        assert "updatedInput" not in answer
        return None
    assert answer["permissionDecision"] == "allow"
    return answer["updatedInput"]["command"]


def needed(call):
    """The refused calls that were one needed command by itself."""
    command = call["command"]
    one = not any(c in command for c in ";|&<>")
    return one and (
        (
            command.startswith("/tmp/caller-eval-")
            and "/bin/superclaude review " in command
        )
        or (command.startswith("uv run ") and "validate_scoring.py" in command)
    )


def test_every_refused_call_of_the_trials(run_folder):
    calls = json.loads((TRIAL / "denied-bash.json").read_text())
    allowed = 0
    for call in calls:
        command = re.sub(
            r"/tmp/caller-eval-[a-z0-9_]{8}", str(run_folder), call["command"]
        )
        if not call["whole"] and needed(call):
            command = command.rsplit(" ", 1)[0]  # the record cut the last word in half
        assert (ask(run_folder, command) is not None) is needed(call), call
        allowed += needed(call)
    assert allowed >= 4


@pytest.mark.parametrize(
    "command",
    [
        "superclaude review panel resolve --run-id t",
        "superclaude review panel resolve --template @wonsol --run-id t",
        "superclaude review panel resolve --template=@wonsol --run-id t",
        "{root}/bin/superclaude review merge report/a.md",
        "test -f report/a.md",
        "sha256sum report/a.md",
        "mv report/REPORT.md.draft report/REPORT.md",
        "cd {root}/report && sha256sum a.md",
        "cd report && superclaude review merge a.md",
        "python3 -I {root}/" + SCRIPT + " --help",
        "python ~/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py x",
        "uv run --no-project --no-sync python -I \"$HOME/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py\" x",
        "uv run --offline -I python " + SCRIPT,
    ],
)  # fmt: skip
def test_the_hook_allows_what_is_meant(run_folder, command):
    assert ask(run_folder, command.format(root=run_folder))


def test_the_hook_runs_the_scoring_check_with_its_own_interpreter(run_folder):
    said = ask(run_folder, f"uv run python {SCRIPT} --help")
    assert said == shlex.join(
        [sys.executable, "-I", "-B", str(run_folder / SCRIPT), "--help"]
    )


@pytest.mark.parametrize(
    "command",
    [
        "superclaude review merge a; env",
        "superclaude review merge a | cat",
        "superclaude review merge a & env",
        "superclaude review merge a && env",
        "superclaude review merge a || env",
        "superclaude review merge a > out",
        "superclaude review merge a < in",
        "superclaude review merge `env`",
        "superclaude review merge $(env)",
        "superclaude review merge a\nenv",
        "superclaude review merge $ANTHROPIC_AUTH_TOKEN",
        "superclaude review merge $HOMEX",
        "superclaude review merge report/*",
        "superclaude install",
        "superclaude",
        "cd /etc && superclaude review merge a",
        "cd report/out && test -f a",
        "cd report/.. && test -f a",
        "cd report && cd report && test -f a",
        "sha256sum /etc/hosts",
        "sha256sum report/out/hosts",
        "sha256sum --check report/a.md",
        "mv report/a.md report/REPORT.md",
        "mv -f report/REPORT.md.draft report/REPORT.md",
        "python3 report/script.py",
        "python3 ../other/validate_scoring.py",
        "python3 -c 1",
        "uv run --with pyyaml python " + SCRIPT,
        "uv run " + SCRIPT,
        "env python3 " + SCRIPT,
        "X=1 python3 " + SCRIPT,
        "cat report/a.md",
        "",
        "superclaude review 'unclosed",
        # what the security review found
        "superclaude review merge --files report/list.tsv",
        "superclaude review ledger revise --old-files=report/a.md",
        "superclaude review caller-eval cases --dev report/d --out report/o",
        "superclaude review replay --root report --inputs home/x --write-inputs",
        "superclaude review safety-scan report/a.md",
        "superclaude review handoff eval",
        "superclaude review merge --out home/.claude/settings.json",
        "superclaude review merge --ledger=home/x.json",
        "superclaude review merge --out report/../home/x",
        "superclaude review merge -o report/x",
        "test -e /etc/shadow",
        "python3 " + SCRIPT + " /etc/hosts",
        "echo $HOME",
        "ls",
        # what the second security review found
        'superclaude review manifest init --out ""',
        "superclaude review manifest init --out=",
        "superclaude review cluster report --out",
        "cd home && superclaude review manifest init --out .",
        "superclaude review panel grader --candidates report/a.md",
        "superclaude review panel resolve --template report/p.json --run-id t",
        "superclaude review panel resolve --template=report/p.json --run-id t",
        "superclaude review panel resolve --run-id t --template",
        "superclaude review panel resolve --template @wonsol --template report/p.json --run-id t",
        "superclaude review panel -- grader --run-id r",
        "superclaude review -- caller-eval",
    ],
)  # fmt: skip
def test_the_hook_denies_the_rest(run_folder, command):
    assert ask(run_folder, command) is None


IDENTITY = "superclaude review identity "
CHECK = IDENTITY + "check --out {report} --run-id r --agent-id a1"
JOINED_CHECK = (
    CHECK + " --agent-id a2 --failed t1-2 --contract {report}/return-contract.yaml"
)
ADVANCE = (
    "superclaude review manifest advance --out {report} --stage published "
    "--report-draft {report}/REPORT.md.draft"
)
RENAME = "mv {report}/REPORT.md.draft {report}/REPORT.md"
RECORD = (
    IDENTITY + "record --out {report} --run-id r --step document-loop --round 1 "
    "--reviewer-id t1-1"
)
RESOLUTION = " --resolution {report}/panel/resolution.json"


@pytest.mark.parametrize(
    "command",
    [
        "superclaude review check-launch --launch-role reflect-reviewer",
        IDENTITY + "check --help",
        RECORD + " --agent-id a1" + RESOLUTION,
        RECORD + " --failure-reason agent_type_not_found" + RESOLUTION,
        RECORD + " --agent-id a2 --reask" + RESOLUTION,
        IDENTITY + "record --out {report} --run-id r --step reflect-pre --round 1 "
        "--reviewer-id t1-1 --agent-id a1 --requested sonnet "
        "--replaced-panel agent_file_missing",
        CHECK + " --agent-id a2 --failed t1-2",
        "{root}/bin/superclaude review identity check --out report --run-id r",
        JOINED_CHECK + " && " + ADVANCE,
        JOINED_CHECK + " && " + RENAME,
    ],
)  # fmt: skip
def test_the_hook_allows_the_identity_and_launch_commands(run_folder, command):
    command = command.format(root=run_folder, report=run_folder / "report")
    expected = [
        shlex.join(
            [str(run_folder / "bin/superclaude"), *words[1:]]
            if words[0].endswith("superclaude")
            else words
        )
        for words in (shlex.split(part) for part in command.split(" && "))
    ]
    assert ask(run_folder, command) == " && ".join(expected)


@pytest.mark.parametrize(
    "command",
    [
        # other subcommands and other roles
        "superclaude review identity",
        "superclaude review identity --help",
        IDENTITY + "record --help",
        IDENTITY + "show --out {report}",
        IDENTITY + "check --help --out {report}",
        "superclaude review check-launch",
        "superclaude review check-launch --launch-role general-purpose",
        "superclaude review check-launch --launch-role=reflect-reviewer",
        "superclaude review check-launch --launch-role reflect-reviewer --help",
        # other options, other spellings and repeats
        CHECK + " --tiers report/a.md",
        IDENTITY + "check --out={report} --run-id r",
        CHECK + " --out home",
        CHECK + " --failed",
        CHECK + " --failed --help",
        CHECK + " --reask",
        RECORD + " --agent-id a1 --agent-id a2" + RESOLUTION,
        RECORD + " --contract {report}/return-contract.yaml",
        # paths outside the report folder, or not the file the instructions name
        IDENTITY + "check --out home --run-id r",
        IDENTITY + "check --out report/out --run-id r",
        IDENTITY + "check --out report/../home --run-id r",
        IDENTITY + "check --run-id r",
        RECORD + " --resolution home/panel/resolution.json",
        RECORD + " --resolution {report}/a.md",
        CHECK + " --contract home/return-contract.yaml",
        CHECK + " --contract {report}/a.md",
        # other joined and redirected forms
        CHECK + " && " + RENAME,
        JOINED_CHECK + " && mv {report}/a.md {report}/REPORT.md",
        JOINED_CHECK + " && env",
        JOINED_CHECK + " && test -f report/a.md",
        JOINED_CHECK + " && superclaude review manifest init --out {report}",
        JOINED_CHECK + " && " + ADVANCE.replace("published", "validated"),
        JOINED_CHECK + " && " + ADVANCE.replace("REPORT.md.draft", "a.md"),
        JOINED_CHECK + " && " + ADVANCE + " --payload {report}/a.md",
        JOINED_CHECK + " && " + ADVANCE.replace("--out {report}", "--out home"),
        JOINED_CHECK + " && " + RENAME + " && env",
        JOINED_CHECK + " || " + RENAME,
        JOINED_CHECK + "; " + RENAME,
        JOINED_CHECK + " | cat",
        JOINED_CHECK + " > report/a.md",
        CHECK + " 2>&1",
        RENAME + " && " + JOINED_CHECK,
        ADVANCE + " && " + RENAME,
        RECORD + " --agent-id a1" + RESOLUTION + " && " + RENAME,
        "superclaude review check-launch --launch-role reflect-reviewer && " + RENAME,
        "superclaude review panel resolve --run-id t && " + CHECK,
        # both joined calls must be superclaude's own, or the rename
        "test " + JOINED_CHECK.removeprefix("superclaude ") + " && " + RENAME,
        "test " + JOINED_CHECK.removeprefix("superclaude ") + " && " + ADVANCE,
        JOINED_CHECK + " && test " + ADVANCE.removeprefix("superclaude "),
        "cd {report} && " + CHECK,
        "cd {report} && superclaude review check-launch --launch-role reflect-reviewer",
    ],
)  # fmt: skip
def test_the_hook_still_refuses_around_the_new_commands(run_folder, command):
    command = command.format(root=run_folder, report=run_folder / "report")
    assert ask(run_folder, command) is None


def test_the_hook_fails_closed_on_input_it_cannot_read(run_folder):
    done = subprocess.run(
        [sys.executable, "-I", str(run_folder / "bin/guard.py")],
        input="not json",
        capture_output=True,
        text=True,
    )
    assert done.returncode == 2 and done.stdout == ""


def test_a_missing_report_is_not_replaced_by_its_namesake(tmp_path):
    from superclaude.cli.review.caller_eval import score as scoring

    write(tmp_path / "report/r.md", "other")
    named = scoring._in_report(
        "/tmp/caller-eval-ab12cd_9/report/sub/r.md", tmp_path / "report"
    )
    assert named == (tmp_path / "report/sub/r.md").resolve() and not named.exists()


def test_the_launcher_names_no_git_folder(tmp_path):
    text = runs.launcher_text(tmp_path)
    assert 'os.environ["GIT_DIR"] = os.devnull' in text
    assert text.index("GIT_DIR") < text.index("from superclaude.cli.main import main")


@pytest.mark.parametrize("link", ["input/creds.txt", "input/sub", "key.json", "."])
def test_a_link_in_an_authored_case_stops_the_build(sources, tmp_path, link):
    dev, out = sources
    folder = out / "authored/CL-2"
    target = tmp_path / "elsewhere"
    if link == ".":
        folder.rename(target)
        path = folder
    else:
        path = folder / link
        if path.exists():
            path.rename(target)
        else:
            write(target, "x")
    path.symlink_to(target)
    result = cli("cases", "--dev", dev, "--out", out)
    assert result.exit_code != 0 and f"{path} is a symlink" in result.output
    assert not (out / "cases.json").exists()


@pytest.mark.parametrize("joined", ["; test -f report/a.md", "; sha256sum report/a.md"])
def test_a_joined_call_is_refused_with_how_to_retry(run_folder, joined):
    event = {
        "tool_input": {
            "command": "superclaude review panel resolve --run-id t" + joined
        },
        "cwd": str(run_folder),
    }
    done = subprocess.run(
        [sys.executable, "-I", str(run_folder / "bin/guard.py")],
        input=json.dumps(event),
        capture_output=True,
        text=True,
        check=True,
    )
    answer = json.loads(done.stdout)["hookSpecificOutput"]
    assert answer["permissionDecision"] == "deny"
    assert (
        "one command at a time, each in its own call"
        in answer["permissionDecisionReason"]
    )


def test_only_the_briefed_agents_of_a_reflect_run_are_reviewers(tmp_path):
    lines = (FIXTURES / "caller_eval_np2_agents.jsonl").read_text().splitlines()
    agents = [json.loads(line) for line in lines]
    report = tmp_path / "report"
    for n in (1, 2):
        write(report / f"reviewer-briefs/reviewer-{n}.md", f"the brief {n}\n")
    found = [
        a["agent"]
        for a in agents
        if a["type"] == "reflect-reviewer"
        and runs._holds_reflect_brief(a["first_prompt_start"], report)
    ]
    assert len(agents) == 12 and found == [
        "agent-a9408a6aa3a28d41e",
        "agent-a53bdbeb35d93ac7b",
    ]
    assert runs._holds_reflect_brief("Review this: the brief 2", report)


def test_a_named_model_request_served_by_another_model_is_invalid(study):
    _, _, go = study
    fake = Fake()
    fake.agents[-1] = ("v1", "claude-haiku-5-5", "claude-opus-5-6")
    record, _ = go(fake)
    assert not record["valid"]
    assert any("substituted request" in r for r in record["reasons"])
    assert record["calls"][-1]["prompt"] == "check"


@pytest.mark.parametrize(
    ("card", "expected"),
    [
        ("/gone/reviewer-cards/c.yaml", "right"),
        ("report/reviewer-cards/c.yaml", "right"),
        ("/gone/missing/c.yaml", ""),
    ],
)
def test_a_card_is_read_at_its_recorded_path_not_by_name(tmp_path, card, expected):
    write(tmp_path / "report/a/c.yaml", "model_class: wrong\n")
    write(tmp_path / "report/c.yaml", "model_class: wrong\n")
    write(tmp_path / "report/reviewer-cards/c.yaml", "model_class: right\n")
    assert runs._card_model(tmp_path / "report", card) == expected


def test_taken_proxy_slots_stop_with_one_line(study, monkeypatch):
    _, _, go = study
    fake = Fake()

    def taken(slot, **_):
        raise runs.proxy.ProxyError(f"port of slot {slot} is taken")

    fake.open_proxy = taken
    monkeypatch.setattr(runs, "SLOT_WAIT_S", 0)
    with pytest.raises(click.ClickException, match="run at most 3 at once"):
        go(fake)


def test_a_model_served_under_its_second_name_holds_its_seat():
    assert runs._seats_by_model(["grok-4.7-build"], ["grok-4.7"]) == []
    assert runs.family("grok-4.7-build", {"grok-4.7": "grok"}) == "grok"
    assert not runs._same("grok-4.7", "gpt-6.1-sol")


@pytest.mark.parametrize(
    "name",
    [
        "home/.claude/agents/steal.md",
        ".claude/settings.json",
        "docs/.claude/agents/a.md",
        ".mcp.json",
        ".superclaude/review-panel.json",
        ".git/config",
        "bin/superclaude",
        "report/REPORT.md",
    ],
)
def test_a_case_file_that_would_configure_the_session_stops_the_run(study, name):
    _, root, go = study
    write(root / "cases/C1/input" / name, "x")
    fake = Fake()
    with pytest.raises(click.ClickException, match="a case input may not hold"):
        go(fake)
    assert not fake.order


def test_a_recorded_path_that_leaves_the_report_reads_nothing(tmp_path):
    from superclaude.cli.review.caller_eval import score as scoring

    write(tmp_path / "report/r.md", "other")
    named = scoring._in_report("../elsewhere/r.md", tmp_path / "report")
    assert not named.exists()


@pytest.mark.parametrize("folder", ["cases", "cases/C1", "cases/C1/input"])
def test_a_case_folder_that_is_a_link_stops_the_run(study, tmp_path, folder):
    _, root, go = study
    (root / folder).rename(tmp_path / "moved")
    (root / folder).symlink_to(tmp_path / "moved")
    fake = Fake()
    with pytest.raises(
        click.ClickException, match="a symlink|a case input may not hold"
    ):
        go(fake)
    assert not fake.order


def test_a_recorded_run_with_its_engine_key_at_the_top_level_is_valid(tmp_path):
    saved = FIXTURES / "caller_eval_trial6_np2"
    report = tmp_path / "report"
    shutil.copytree(saved, report)
    record = json.loads((saved / "calls.json").read_text())
    stamp = "2026-12-30T10:00:00"
    lines = [f"{stamp} RESPONSE backend served model={m}" for m in record["served"]]
    lines += [
        f"{stamp} AGENT asked={c['asked']} agent={c['agent']} served={c['served']}"
        for c in record["calls"]
    ]
    agents = {
        c["agent"]: {
            "type": c["type"],
            "prompt": c["prompt"].replace("/tmp/caller-eval-_81v1au8", str(tmp_path)),
        }
        for c in record["calls"]
    }

    def judge(extra=()):
        return runs.judge_run(
            "reflect",
            "pre",
            report,
            "\n".join([*lines, *extra]) + "\n",
            {name: {} for name in record["models"]},
            agents,
            list(panel.load_tiers()["environments"]["anthropic-only"]["launch"]),
            panel.load_tiers(),
            "anthropic-only",
            tmp_path,
        )

    found = judge()
    assert found["problems"] == [] and found["blocking"] == 1
    # one more answer that no agent asked for is the main session's
    other = f"{stamp} RESPONSE backend served model=claude-opus-5-6"
    assert judge([other])["problems"] == ["main session served by 'claude-opus-5-6'"]
    # without the key the manifest and cards are judged
    contract = report / "return-contract.yaml"
    contract.write_text(contract.read_text().replace("t2_engine_effective: panel", ""))
    assert judge()["notes"] == ["t2_engine_effective missing from the contract"]
    (report / "panel/cards/reviewer-2.md").unlink()
    assert judge()["problems"]


def test_the_judge_gets_every_citation_of_a_finding(tmp_path):
    from superclaude.cli.review.caller_eval import score as scoring

    report = tmp_path / "report"
    ledger(report, {"L1": ("two places", "a")})
    cites = [
        {"role": "source", "path": f"src/{n}.py", "line_start": 1, "line_end": 1}
        for n in "ab"
    ]
    text = (report / "r.md").read_text()
    text = text.replace(
        '"claim": "two places"',
        f'"claim": "two places", "citations": {json.dumps(cites)}',
    )
    write(report / "r.md", text)
    found, texts = scoring.report_findings(tmp_path, "spec-panel")
    assert found[0]["citations"] == cites
    assert {"src/a.py", "src/b.py"} <= set(texts)


def test_a_linked_input_stops_the_score(scored, unchanged, tmp_path):
    _, root, _, _ = scored
    (root / "cases/C1/input").rename(tmp_path / "moved")
    (root / "cases/C1/input").symlink_to(tmp_path / "moved")
    with pytest.raises(click.ClickException, match="a case input may not hold"):
        run_score(scored, tmp_path / "out")


@pytest.mark.parametrize("linked", ["report/REPORT.md", "report"])
def test_a_link_in_a_run_folder_stops_the_score(scored, unchanged, tmp_path, linked):
    _, _, records, _ = scored
    path = records / "spec-panel/C1/rep1" / linked
    target = tmp_path / "private"
    if path.exists():
        path.rename(target)
    else:
        write(target, "a private file")
    path.symlink_to(target)
    with pytest.raises(click.ClickException, match=f"{linked} is a symlink"):
        run_score(scored, tmp_path / "out")


def test_a_missing_reviewer_is_invalid_when_a_family_is_unknown(study):
    _, _, go = study
    fake = Fake("reflect", "post")
    fake.files["return-contract.yaml"]["reviewer_models"] = ["sonnet", "no-such-model"]
    del fake.agents[0]
    record, _ = go(fake, "reflect", "C2")
    assert not record["valid"]
    assert any("1 briefed reviewer(s) ran, 2 needed" in r for r in record["reasons"])


def test_the_private_home_holds_only_the_needed_agents(tmp_path):
    runs.install_home(tmp_path / "home")
    found = {p.stem for p in (tmp_path / "home/.claude/agents").rglob("*.md")}
    assert found == runs.NEEDED_AGENTS
    assert "python-expert" not in found
    # every agent type the trial-1 to trial-7 records hold is installed or built in
    seen = {
        "audit-validator",
        "confidence-calibrator",
        "debate-orchestrator",
        "decide-seat-gpt-6-1-sol",
        "decide-seat-muse-ember-1-1",
        "decide-seat-muse-wonder-1-0",
        "evidence-validator",
        "merge-executor",
        "reflect-reviewer",
        "reuse-auditor",
    }
    assert seen <= found and not {"general-purpose", "Explore"} & found


def test_the_private_home_keeps_exactly_the_shipped_reviewer_files(tmp_path):
    agents = tmp_path / "home/.claude/agents"
    write(agents / "reflect-reviewer-planted.md", "---\nname: planted\n---\n")
    runs.install_home(tmp_path / "home")
    kept = {p.name for p in agents.rglob("reflect-reviewer*.md")}
    shipped = {p.name for p in (runs.PACKAGE / "agents").glob("reflect-reviewer*.md")}
    assert kept == shipped and len(shipped) == 5


@pytest.mark.parametrize(("total", "valid"), [(40, True), (41, False)])
def test_a_run_that_starts_too_many_agents_is_invalid(study, total, valid):
    _, _, go = study
    fake = Fake()
    fake.agents += [
        (f"v{n}", "claude-sonnet-5-6", "claude-sonnet-5-6")
        for n in range(2, total - len(fake.agents) + 2)
    ]
    assert len(fake.agents) == total
    record, _ = go(fake)
    assert record["valid"] is valid, record["reasons"]
    if not valid:
        assert f"the run started {total} agents, more than 40" in record["reasons"]


def _planted(path, target):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.symlink_to(target)


@pytest.mark.parametrize("name", ["cases.json", "cases", "keys/SD-1.json"])
def test_cases_writes_through_no_planted_link(sources, tmp_path, name):
    dev, out = sources
    target = tmp_path / "theirs"
    _planted(out / name, target)
    result = cli("cases", "--dev", dev, "--out", out)
    assert result.exit_code != 0 and "a symlink" in result.output
    assert not target.exists()


def test_freeze_writes_through_no_planted_link(built, tmp_path):
    out, package = built
    target = tmp_path / "theirs"
    _planted(out / "freeze.json", target)
    with pytest.raises(click.ClickException, match="a symlink"):
        cases.freeze(out, package)
    assert not target.exists()


@pytest.mark.parametrize("name", ["spec-panel", "spec-panel/C1", "spec-panel/C1/rep1"])
def test_run_copies_through_no_planted_link(study, tmp_path, name):
    _, _, go = study
    target = tmp_path / "theirs"
    target.mkdir()
    _planted(go.runs / name, target)
    fake = Fake()
    with pytest.raises(click.ClickException, match="a symlink"):
        go(fake)
    assert not fake.order and not list(target.iterdir())


def test_run_refuses_a_rep_folder_that_exists(study):
    _, _, go = study
    (go.runs / "spec-panel/C1/rep1").mkdir(parents=True)
    fake = Fake()
    with pytest.raises(click.ClickException, match="already exists"):
        go(fake)
    assert not fake.order


@pytest.mark.parametrize("name", ["score.json", "score.md", "judge-replies"])
def test_score_writes_through_no_planted_link(scored, unchanged, tmp_path, name):
    target = tmp_path / "theirs"
    _planted(tmp_path / "out" / name, target)
    judge = FakeJudge()
    with pytest.raises(click.ClickException, match="a symlink"):
        run_score(scored, tmp_path / "out", judge)
    assert not judge.prompts and not target.exists()


def test_replay_writes_through_no_planted_link(tmp_path):
    (tmp_path / "root").mkdir()
    target = tmp_path / "theirs"
    _planted(tmp_path / "list.json", target)
    result = CliRunner().invoke(
        main,
        [
            "review",
            "replay",
            "--root",
            str(tmp_path / "root"),
            "--inputs",
            str(tmp_path / "list.json"),
            "--write-inputs",
        ],
    )
    assert result.exit_code != 0 and "a symlink" in result.output
    assert not target.exists()


def test_a_panel_the_session_made_up_is_invalid(study):
    _, _, go = study
    fake = Fake()
    seats = [
        {"reviewer_id": f"t5a-{n}", "model": "claude-haiku-5-5"} for n in range(1, 9)
    ]
    fake.files["resolution.json"] = {"run_id": "t", "reviewers": seats}
    record, _ = go(fake)
    assert not record["valid"]
    assert any(r.startswith("panel differs: expected") for r in record["reasons"])


def test_a_cited_file_of_any_name_is_loaded_and_a_folder_or_masked_one_is_not(tmp_path):
    from superclaude.cli.review.caller_eval import score as scoring

    repo = tmp_path / "repo"
    write(repo / "Makefile", "build:\n")
    write(repo / "src/masked", "secret answer\n")
    git = ["git", "-C", str(repo), "-c", "user.email=t@t", "-c", "user.name=t"]
    for args in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "base"]):
        subprocess.run([*git, *args], check=True)
    base = subprocess.run(
        [*git, "rev-parse", "HEAD"], check=True, capture_output=True, text=True
    ).stdout.strip()
    case = {"base": base, "masked_paths": ["src/masked"]}
    cited = [scoring.Cited(p) for p in ("Makefile", "src", "src/masked", "../x")]
    shown = scoring.cited_files(cited, set(), repo, case)
    assert "#### Makefile\n\nbuild:" in shown and "secret answer" not in shown
    for name in ("src", "src/masked", "../x"):
        assert f"#### {name}: not available" in shown


def test_a_run_record_is_renamed_into_place_and_kept_when_it_cannot_be(study, tmp_path):
    _, _, go = study
    record, out = go(Fake())
    assert [p.name for p in out.parent.iterdir()] == ["rep1"]
    report = tmp_path / "report"
    report.mkdir()
    with pytest.raises(click.ClickException, match="the record is kept in") as error:
        runs._publish(go.runs, out, report, "{}", [])
    kept = Path(str(error.value.message).split(" in ")[1].split(";")[0])
    assert (kept / "run.json").read_text() == "{}"
    assert json.loads((out / "run.json").read_text()) == record


def test_cases_leaves_no_staging_folder(sources):
    dev, out = sources
    for _ in range(2):
        assert cli("cases", "--dev", dev, "--out", out).exit_code == 0
    assert not list(out.glob(".cases-*"))


def test_a_run_record_survives_a_report_that_cannot_be_copied(
    study, tmp_path, monkeypatch
):
    _, _, go = study
    go.runs.mkdir(parents=True, exist_ok=True)
    out = go.runs / "spec-panel/C1/rep1"

    def full(*_):
        raise OSError("no space left")

    monkeypatch.setattr(runs, "_copy_reports", full)
    with pytest.raises(click.ClickException, match="the record is kept in"):
        runs._publish(go.runs, out, tmp_path, "{}", [])
    assert [p.read_text() for p in out.parent.glob(".rep1-*/run.json")] == ["{}"]
    _planted(go.runs / "reflect", tmp_path)
    monkeypatch.undo()
    with pytest.raises(click.ClickException, match="the record is kept in") as error:
        runs._publish(go.runs, go.runs / "reflect/C1/rep1", tmp_path, "{}", [])
    kept = Path(error.value.message.split(" in ")[1].split(";")[0])
    assert (kept / "run.json").read_text() == "{}" and not (tmp_path / "C1").exists()
    shutil.rmtree(kept)


@pytest.mark.parametrize(
    "path", ["a\x00b", "a\ud800b", "x\n#### forged", "a" * 200_000]
)
def test_an_odd_citation_path_does_not_stop_the_score(tmp_path, path):
    from superclaude.cli.review.caller_eval import score as scoring

    case = {"base": "HEAD", "masked_paths": []}
    shown = scoring.cited_files([scoring.Cited(path)], set(), tmp_path, case)
    assert "not available" in shown and "\n#### forged" not in shown


def _open(folder, mode=0o777):
    folder.mkdir(parents=True, exist_ok=True)
    folder.chmod(mode)
    return folder


def test_a_folder_others_can_write_to_is_refused(tmp_path, monkeypatch):
    with pytest.raises(click.ClickException, match="anyone may write to it"):
        cases.private_folder(_open(tmp_path / "open") / "out")
    sticky = _open(tmp_path / "sticky", 0o1777)
    with pytest.raises(click.ClickException, match="anyone may write to it"):
        cases.private_folder(sticky)
    cases.private_folder(sticky / "out")
    # made at once, so that nobody else can make it first
    assert (sticky / "out").stat().st_mode & 0o777 == 0o700
    cases.private_folder(tmp_path / "under-tmp")
    cases.private_folder(Path(__file__).parent)
    inside = tmp_path / "runs"
    _open(inside / "a")
    cases.private_folder(inside, contents=False)
    with pytest.raises(click.ClickException, match="anyone may write to it"):
        cases.private_folder(inside)
    (tmp_path / "link").symlink_to(_open(tmp_path / "open2") / "gone")
    with pytest.raises(click.ClickException, match="anyone may write to it"):
        cases.private_folder(tmp_path / "link")
    own = os.getgid()
    shared = _open(tmp_path / "shared", 0o775)
    monkeypatch.setattr(os, "getgid", lambda: own + 1)
    with pytest.raises(click.ClickException, match=f"group {own} may write to it"):
        cases.private_folder(shared)
    monkeypatch.setattr(os, "getuid", lambda: 12345)
    with pytest.raises(click.ClickException, match="it belongs to user"):
        cases.private_folder(tmp_path)


def test_cases_and_freeze_refuse_an_open_folder(sources, built, tmp_path):
    dev, _ = sources
    result = cli("cases", "--dev", dev, "--out", _open(tmp_path / "open") / "out")
    assert result.exit_code != 0 and "is not private" in result.output
    assert not (tmp_path / "open/out").exists()
    out, package = built
    _open(out)
    with pytest.raises(click.ClickException, match="is not private"):
        cases.freeze(out, package)
    result = cli("freeze", "--dir", out, "--check")
    assert result.exit_code != 0 and "is not private" in result.output


def test_run_refuses_an_open_folder(study, tmp_path):
    _, _, go = study
    go.runs = _open(tmp_path / "open") / "runs"
    fake = Fake()
    with pytest.raises(click.ClickException, match="is not private"):
        go(fake)
    assert not fake.order


@pytest.mark.parametrize("folder", ["records", "records/spec-panel", "out"])
def test_score_refuses_an_open_folder(scored, unchanged, tmp_path, folder):
    _open(tmp_path / folder)
    judge = FakeJudge()
    with pytest.raises(click.ClickException, match="is not private"):
        run_score(scored, tmp_path / "out", judge)
    assert not judge.prompts


def test_the_folder_that_is_checked_is_the_one_that_is_used(tmp_path):
    sticky = _open(tmp_path / "sticky", 0o1777)
    (tmp_path / "link").symlink_to(sticky / "gone")
    cases.private_folder(tmp_path / "link")
    assert (sticky / "gone").stat().st_mode & 0o777 == 0o700
    sub = _open(tmp_path / "open", 0o777) / "sub"
    sub.mkdir(mode=0o755)
    (tmp_path / "s").symlink_to(sub)
    with pytest.raises(click.ClickException, match="anyone may write to it"):
        cases.private_folder(tmp_path / "s/../out")
