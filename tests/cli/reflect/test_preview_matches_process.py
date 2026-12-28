"""Issue 563: the ``--print-command`` / ``--dry-run`` preview must show the plan of
the route that a real run takes, not a prompt that route never sends.

Model-free. The only channels are the stub transport and a fake ``Popen``. The fake
replaces the NAME ``subprocess`` inside ``superclaude.cli.pipeline.process`` with a
namespace (never ``process_mod.subprocess.Popen``: that is the shared standard-library
module, which ``config.py`` also uses for git). The production ``ClaudeProcess`` stays
in place, so the argv and stdin it hands to ``Popen`` are the real ones.

Real arm note: with ``--transport stub`` the Tier-2 ensemble still launches one
adversarial scorer through ``ClaudeProcess`` when at least two reviewers succeed.
Issue 565 reports that behaviour as a defect; this module pins it as it is today, so
a change coming from 565 is recognised here.
"""

from __future__ import annotations

import dataclasses
import re
import shlex
import subprocess
import types
from pathlib import Path

import pytest

import superclaude.cli.pipeline.process as process_mod
import superclaude.cli.reflect.runner as runner_mod
from superclaude.cli.reflect.commands import reflect_group
from superclaude.cli.reflect.config import resolve_config
from superclaude.cli.reflect.ensemble import (
    ADVERSARIAL_SUBRUN_DIR,
    SWARM_SUBRUN_DIR,
    build_worker_prompt,
)
from superclaude.cli.reflect.runner import ReflectRunner
from superclaude.cli.swarm.transports.stub import StubTransport

BRIEF_OPEN = "--- reviewer brief ---\n"
BRIEF_CLOSE = "--- end reviewer brief ---"
OPTIONS_LINE = "Set but carried by no reviewer or scorer prompt"
REAL_NAME = re.compile(r"^reflect-review-(\d{2})-.+\.final\.md$")
PREVIEW_NAME = re.compile(r"^reflect-review-(\d{2})-<model>\.final\.md$")
CREDENTIAL_ENV = (
    "T2ProxyUrl",
    "T2ProxyKey",
    "T2Model01",
    "T2Model02",
    "T2Model03",
    "T2Model04",
    "T1ProxyUrl",
    "T1ProxyKey",
    "T1Model01",
    "T1Model02",
)


class FakePopen:
    """Records argv and cwd; its stdin is a real file so the prompt can be read back."""

    calls: list["FakePopen"] = []
    stdin_dir: Path

    def __init__(self, argv, **kw):
        self.argv = list(argv)
        self.cwd = kw.get("cwd")
        self.pid = 4242 + len(FakePopen.calls)
        self.returncode = None
        self.stdin_path = FakePopen.stdin_dir / f"stdin-{len(FakePopen.calls)}.bin"
        self.stdin = open(self.stdin_path, "wb")
        FakePopen.calls.append(self)

    def wait(self, timeout=None):
        # ClaudeProcess.wait() maps a None returncode to -1, which would change the
        # scorer path; a clean exit is what the real arm needs.
        self.returncode = 0
        return 0

    def poll(self):
        return self.returncode

    def stdin_text(self) -> str:
        return self.stdin_path.read_text(encoding="utf-8")


@pytest.fixture(autouse=True)
def _clean_model_env(monkeypatch):
    """The model and the executor class come from these variables; pin them off."""
    monkeypatch.delenv("ANTHROPIC_MODEL", raising=False)
    monkeypatch.delenv("EXECUTOR_MODEL_CLASS", raising=False)


@pytest.fixture
def fake_process(monkeypatch, tmp_path):
    """Install the fake process boundary and spy on every reviewer prompt."""
    FakePopen.calls = []
    FakePopen.stdin_dir = tmp_path / "fake-stdin"
    FakePopen.stdin_dir.mkdir()
    sent: list[str] = []
    original_send = StubTransport.send

    def spy(self, prompt, timeout):
        sent.append(prompt)
        return original_send(self, prompt, timeout)

    monkeypatch.setattr(StubTransport, "send", spy)
    monkeypatch.setattr(
        process_mod,
        "subprocess",
        types.SimpleNamespace(
            Popen=FakePopen,
            PIPE=subprocess.PIPE,
            TimeoutExpired=subprocess.TimeoutExpired,
        ),
    )
    # Anti-vacuity guards: the production class is in place, the fake is installed
    # at the process boundary, and the shared standard-library Popen is untouched.
    assert process_mod.subprocess.Popen is FakePopen
    assert subprocess.Popen is not FakePopen
    return types.SimpleNamespace(calls=FakePopen.calls, sent=sent)


def _invoke_preview(cli_runner, tasklist, out, depth, reviewers, flag):
    return cli_runner.invoke(
        reflect_group,
        [
            "run",
            str(tasklist),
            "--transport",
            "stub",
            "--reviewers",
            str(reviewers),
            "--depth",
            depth,
            "--output",
            str(out),
            flag,
        ],
    )


def _config(tasklist, out, depth="standard", reviewers=2, **overrides):
    params = dict(
        depth=depth,
        model="opus",
        transport="stub",
        reviewers=reviewers,
        output_dir=out,
        promote=True,
    )
    params.update(overrides)
    return resolve_config(str(tasklist), **params)


def _scorer_section(text: str) -> str:
    assert "[2/2] SCORER" in text
    return text.split("[2/2] SCORER", 1)[1]


def _scorer_line(text: str, prefix: str) -> str:
    for line in _scorer_section(text).splitlines():
        if line.startswith(prefix):
            return line[len(prefix) :]
    raise AssertionError(f"no line starting {prefix!r} in the scorer section")


def _brief(text: str) -> str:
    assert BRIEF_OPEN in text and BRIEF_CLOSE in text
    between = text.split(BRIEF_OPEN, 1)[1].split(BRIEF_CLOSE, 1)[0]
    return between.removesuffix("\n")


def _list_after(tokens: list[str], flag: str) -> list[str]:
    return tokens[tokens.index(flag) + 1].split(",")


def _index_of(pattern: re.Pattern[str], path: str) -> int:
    match = pattern.match(Path(path).name)
    assert match is not None, path
    return int(match.group(1))


# ---------------------------------------------------------------- preview arm


@pytest.mark.parametrize("flag", ["--print-command", "--dry-run"])
@pytest.mark.parametrize("reviewers", [1, 2, 3])
@pytest.mark.parametrize("depth", ["standard", "deep"])
def test_preview_arm_shows_ensemble_route_and_launches_nothing(
    depth,
    reviewers,
    flag,
    temp_tasklist,
    patch_git,
    patch_runner_env,
    cli_runner,
    fake_process,
    tmp_path,
) -> None:
    out = tmp_path / "out"
    result = _invoke_preview(cli_runner, temp_tasklist, out, depth, reviewers, flag)
    assert result.exit_code == 0, result.output
    assert len(fake_process.calls) == 0
    assert len(fake_process.sent) == 0
    assert not out.exists()
    text = result.output
    assert "[1/2] REVIEWERS" in text
    assert "[2/2] SCORER" in text
    assert "/sc:adversarial --compare" in text
    assert "/sc:reflect" not in text
    assert "--no-promote" not in text


# ------------------------------------------------------------------ real arm


@pytest.mark.parametrize("reviewers", [1, 2, 3])
@pytest.mark.parametrize("depth", ["standard", "deep"])
def test_preview_equals_real_process_input(
    depth,
    reviewers,
    temp_tasklist,
    patch_git,
    patch_runner_env,
    cli_runner,
    fake_process,
    tmp_path,
) -> None:
    out = tmp_path / "out"
    # Preview arm first: the real run rewrites the tasklist frontmatter afterwards.
    preview = _invoke_preview(
        cli_runner, temp_tasklist, out, depth, reviewers, "--print-command"
    )
    assert preview.exit_code == 0, preview.output
    assert len(fake_process.calls) == 0 and len(fake_process.sent) == 0
    assert not out.exists()
    text = preview.output

    config = _config(temp_tasklist, out, depth=depth, reviewers=reviewers)
    ReflectRunner(config).run()

    # Reviewers: every slot receives the one brief the preview prints.
    assert len(fake_process.sent) == reviewers
    assert len(set(fake_process.sent)) == 1
    assert fake_process.sent[0] == _brief(text)

    if reviewers == 1:
        # The scorer gate is 2 reviewers; the preview still shows the conditional section.
        assert len(fake_process.calls) == 0
        assert "[2/2] SCORER" in text
        return

    # Scorer: exactly one launch, with the argv and stdin the preview printed.
    assert len(fake_process.calls) == 1
    call = fake_process.calls[0]
    assert call.cwd is None
    assert " ".join(call.argv) == _scorer_line(text, "argv: ")

    real_tokens = shlex.split(call.stdin_text())
    preview_tokens = shlex.split(_scorer_line(text, "stdin: "))
    assert len(real_tokens) == len(preview_tokens)
    assert real_tokens[0] == "/sc:adversarial"
    skip = {
        real_tokens.index("--compare") + 1,
        real_tokens.index("--suspect-source") + 1,
    }
    assert skip == {
        preview_tokens.index("--compare") + 1,
        preview_tokens.index("--suspect-source") + 1,
    }
    for i, (real, shown) in enumerate(zip(real_tokens, preview_tokens)):
        if i not in skip:
            assert real == shown
    assert real_tokens[real_tokens.index("--output") + 1] == str(
        config.output_dir / ADVERSARIAL_SUBRUN_DIR
    )

    swarm_dir = config.output_dir / SWARM_SUBRUN_DIR
    for flag in ("--compare", "--suspect-source"):
        real_paths = _list_after(real_tokens, flag)
        shown_paths = _list_after(preview_tokens, flag)
        assert {Path(p).parent for p in real_paths + shown_paths} == {swarm_dir}
        real_index = [_index_of(REAL_NAME, p) for p in real_paths]
        shown_index = [_index_of(PREVIEW_NAME, p) for p in shown_paths]
        assert real_index == shown_index
    assert _list_after(real_tokens, "--compare") == _list_after(
        real_tokens, "--suspect-source"
    )


# --------------------------------------------------------------- legacy route


@pytest.mark.usefixtures("single_process_route")
def test_legacy_route_preview_is_unchanged_and_equals_the_launch_prompt(
    temp_tasklist, patch_git, patch_runner_env, cli_runner, monkeypatch, tmp_path
) -> None:
    """With the process class replaced, the Tier-1 route runs: the preview keeps its
    two printed parts byte for byte, and the prompt it shows is the one launched."""
    constructed: list[dict] = []

    class Recorder:
        def __init__(self, **kwargs):
            constructed.append(kwargs)

        def start(self):
            return None

        def wait(self):
            return 0

    monkeypatch.setattr(runner_mod, "ClaudeProcess", Recorder)
    out = tmp_path / "out"
    config = _config(temp_tasklist, out)
    runner = ReflectRunner(config)
    expected = runner._claude_argv_preview() + "\n" + runner._build_prompt() + "\n"

    result = _invoke_preview(
        cli_runner, temp_tasklist, out, "standard", 2, "--print-command"
    )
    assert result.exit_code == 0, result.output
    assert result.stdout == expected
    assert constructed == []

    runner.run()
    assert len(constructed) == 1
    assert constructed[0]["prompt"] + "\n" == expected.split("\n", 1)[1]


# ------------------------------------------------------------- no credentials


def test_preview_needs_no_credentials(
    temp_tasklist,
    patch_git,
    patch_runner_env,
    cli_runner,
    fake_process,
    monkeypatch,
    tmp_path,
) -> None:
    """The default transport (openai_compat) is never built by the preview."""
    for name in CREDENTIAL_ENV:
        monkeypatch.delenv(name, raising=False)
    out = tmp_path / "out"
    result = cli_runner.invoke(
        reflect_group,
        ["run", str(temp_tasklist), "--output", str(out), "--print-command"],
    )
    assert result.exit_code == 0, result.output
    assert result.exception is None
    assert "[1/2] REVIEWERS" in result.output
    assert "[2/2] SCORER" in result.output
    assert len(fake_process.calls) == 0 and len(fake_process.sent) == 0
    assert not out.exists()


# ------------------------------------------- unreadable and large tasklists


def test_unreadable_tasklist_gives_an_empty_brief_body(
    temp_tasklist, patch_git, tmp_path
) -> None:
    config = _config(temp_tasklist, tmp_path / "out")
    gone = dataclasses.replace(config, tasklist_path=tmp_path / "gone.md")
    text = ReflectRunner(gone)._preview_text()
    assert "[1/2] REVIEWERS" in text and "[2/2] SCORER" in text
    assert _brief(text) == build_worker_prompt(gone)
    assert "Body line one." not in _brief(text)


def test_large_tasklist_prints_in_full(temp_tasklist, patch_git, tmp_path) -> None:
    padding = "Padding line of the large tasklist body.\n" * 7500
    temp_tasklist.write_text(
        temp_tasklist.read_text(encoding="utf-8") + padding, encoding="utf-8"
    )
    assert len(padding.encode("utf-8")) > 300_000
    config = _config(temp_tasklist, tmp_path / "out")
    text = ReflectRunner(config)._preview_text()
    assert _brief(text) == build_worker_prompt(config)
    assert text.count("Padding line of the large tasklist body.") == 7500


# ------------------------------------------------------- options line, header


def test_options_line_absent_at_defaults(
    temp_tasklist, patch_git, patch_runner_env, cli_runner, fake_process, tmp_path
) -> None:
    result = _invoke_preview(
        cli_runner, temp_tasklist, tmp_path / "out", "standard", 2, "--print-command"
    )
    assert result.exit_code == 0, result.output
    assert OPTIONS_LINE not in result.output


def test_options_line_names_no_reachability_from_the_cli(
    temp_tasklist, patch_git, patch_runner_env, cli_runner, fake_process, tmp_path
) -> None:
    result = cli_runner.invoke(
        reflect_group,
        [
            "run",
            str(temp_tasklist),
            "--transport",
            "stub",
            "--output",
            str(tmp_path / "out"),
            "--no-reachability",
            "--print-command",
        ],
    )
    assert result.exit_code == 0, result.output
    line = next(ln for ln in result.output.splitlines() if ln.startswith(OPTIONS_LINE))
    assert "--no-reachability" in line


def test_options_line_names_every_config_only_setting(
    temp_tasklist, patch_git, tmp_path
) -> None:
    config = _config(temp_tasklist, tmp_path / "out")
    spec = tmp_path / "spec.md"
    spec.write_text("# spec\n", encoding="utf-8")
    replaced = dataclasses.replace(
        config,
        spec_path=spec,
        executor_model="sonnet",
        fix=True,
        reachability=False,
    )
    text = ReflectRunner(replaced)._preview_text()
    line = next(ln for ln in text.splitlines() if ln.startswith(OPTIONS_LINE))
    for name in ("spec_path", "executor_model", "--no-reachability", "--fix"):
        assert name in line
    # spec and executor model are not `run` options and must not read like flags.
    assert "--spec" not in line and "--executor-model" not in line


def test_header_shows_depth_transport_reviewers_fallback_and_isolation(
    temp_tasklist, patch_git, tmp_path, monkeypatch
) -> None:
    def must_not_run(*args, **kwargs):
        raise AssertionError("the preview must not create a review snapshot")

    monkeypatch.setattr(runner_mod, "create_review_snapshot", must_not_run)
    out = tmp_path / "out"
    config = _config(temp_tasklist, out, depth="deep", reviewers=3)
    text = ReflectRunner(config)._preview_text()
    first, second = text.splitlines()[:2]
    assert first == (
        "Tier 2 ensemble route (preview only: nothing is launched and no output "
        "directory is created)"
    )
    assert second == (
        "depth=deep transport=stub reviewers=3 fallback=off isolate_reviewers=off"
    )

    laddered = dataclasses.replace(
        config, tier2_fallback_enabled=True, isolate_reviewers=True
    )
    header = ReflectRunner(laddered)._preview_text().splitlines()[1]
    assert "fallback=on (ladder T1Model01 -> T1Model02)" in header
    assert "isolate_reviewers=on" in header
    assert not out.exists()


# ------------------------------------------------------- route predicate table


@pytest.mark.parametrize("production_class", [True, False])
@pytest.mark.parametrize("depth", ["standard", "deep", "quick"])
def test_uses_ensemble_route_truth_table(
    depth, production_class, temp_tasklist, patch_git, monkeypatch, tmp_path
) -> None:
    config = dataclasses.replace(_config(temp_tasklist, tmp_path / "out"), depth=depth)
    if not production_class:
        monkeypatch.setattr(runner_mod, "ClaudeProcess", lambda **kwargs: None)
    # The route follows the depth alone, never what replaced the process class.
    expected = depth in {"standard", "deep"}
    assert ReflectRunner(config)._uses_ensemble_route() is expected
