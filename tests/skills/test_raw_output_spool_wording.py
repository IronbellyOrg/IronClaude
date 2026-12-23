"""Raw output of reflect, troubleshoot, auggie-review and post-release goes to the spool.

The files a run decides from stay in its output folder.
"""

import json
import os
import shlex
import shutil
import signal
import subprocess
import time
from pathlib import Path

import pytest

from tests.evidence.cli_repo import CLI, repo_fixture  # noqa: F401  (``repo``)

ROOT = Path(__file__).resolve().parents[2] / "src/superclaude"
AUGGIE = "skills/sc-auggie-review-protocol/SKILL.md"
OUT = ".dev/reviews/run-1"
TOKEN = "gh" + "p_" + "a1B2" * 9


def _text(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def test_reflect_verification_logs_go_to_the_spool():
    text = _text("skills/sc-reflect-protocol/SKILL.md")
    (rule,) = [line for line in text.splitlines() if line.startswith("- **(g) ")]
    assert "`stdout_path` and `stderr_path` name are raw output" in rule
    assert "spool `.dev/evidence/<run>/`, never under `<output>/`" in rule
    assert "`invocations.yaml` itself stays in `<output>/verify-logs/`" in rule
    assert "`.dev/evidence/.gitignore`" in rule
    assert "A spool file never holds a secret" in rule and "`[REDACTED]`" in rule


def _auggie_script() -> str:
    """The documented Wave 2 command block with its placeholders filled."""
    fence = "```bash\nsuperclaude evidence capture"
    script = (
        fence[len("```bash\n") :]
        + _text(AUGGIE).split(fence, 1)[1].split("\n```", 1)[0]
    )
    for old, new in (
        ("<output-dir>", OUT),
        ("<repo-root>", "."),
        ("<8 quick | 16 standard | 24 deep>", "8"),
        ("<chunk>", "1"),
        ("<run>", "run-1"),
    ):
        script = script.replace(old, new)
    return script


def test_auggie_review_raw_json_and_stderr_go_to_the_spool():
    text = _text(AUGGIE)
    assert "they go to the ignored spool `.dev/evidence/<run>/`" in text
    assert "with recognised secrets removed" in text
    assert "`<output-dir>/REVIEW.md`" in text
    assert "Bash(superclaude evidence capture * -- auggie *)" in text
    assert "`command -v superclaude` (STOP if missing" in text
    script = _auggie_script()
    assert "-- auggie --print" in script
    for gone in (">", "mktemp", "$code"):
        assert gone not in script


@pytest.fixture(name="stand_in")
def stand_in_fixture(repo, tmp_path, monkeypatch):
    """Put a stand-in ``auggie`` and this checkout's ``superclaude`` on ``PATH``."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()

    def add(name: str, body: str) -> None:
        (bin_dir / name).write_text("#!/bin/sh\n" + body)
        (bin_dir / name).chmod(0o755)

    add("superclaude", f'exec {shlex.join(CLI)} "$@"\n')
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    repo.write(f"{OUT}/auggie-prompt-1.txt", "review\n")
    repo.write(f"{OUT}/other.txt", "unrelated\n")
    return add


def _run(repo):
    return subprocess.run(
        ["bash", "-c", _auggie_script()], cwd=repo.path, capture_output=True, text=True
    )


def _no_secret_left(repo, output: str) -> None:
    assert TOKEN not in output
    for path in repo.path.rglob("*"):
        if path.is_file():
            assert TOKEN.encode() not in path.read_bytes(), path
    assert not repo.staging()
    assert (repo.path / OUT / "other.txt").read_text() == "unrelated\n"


@pytest.mark.parametrize("code", [0, 3])
def test_auggie_review_recipe_keeps_no_secret(repo, stand_in, code):
    stand_in("auggie", f'echo "token={TOKEN}"\necho "token={TOKEN}" >&2\nexit {code}\n')
    done = _run(repo)
    assert done.returncode == code, done.stderr
    left = sorted(p.name for p in (repo.path / OUT).iterdir())
    assert left == ["auggie-prompt-1.txt", "auggie-raw-1.md", "other.txt"]
    assert f"\nexit code: {code}\n" in (repo.path / OUT / "auggie-raw-1.md").read_text()
    assert len(repo.spooled()) == 1
    _no_secret_left(repo, done.stdout + done.stderr)


def test_auggie_review_recipe_capture_failure(repo, stand_in):
    stand_in("auggie", f'echo "token={TOKEN}"\nmkdir {OUT}/auggie-raw-1.md\n')
    done = _run(repo)
    assert done.returncode != 0
    assert "E-EVIDENCE-CAPTURE " in done.stderr
    assert "the sanitized raw copy is at .dev/evidence/run-1/" in done.stderr
    _no_secret_left(repo, done.stdout + done.stderr)


def test_auggie_review_recipe_without_superclaude(repo, stand_in, tmp_path):
    only = tmp_path / "only"
    only.mkdir()
    ran = tmp_path / "ran"
    (only / "auggie").write_text(f"#!/bin/sh\necho ran > {shlex.quote(str(ran))}\n")
    (only / "auggie").chmod(0o755)
    done = subprocess.run(
        [shutil.which("bash"), "-c", _auggie_script()],
        cwd=repo.path,
        env={**os.environ, "PATH": str(only)},
        capture_output=True,
        text=True,
    )
    assert done.returncode == 127, done.stderr
    assert not ran.exists()
    _no_secret_left(repo, done.stdout + done.stderr)


def test_auggie_review_recipe_interrupted(repo, stand_in):
    stand_in(
        "auggie",
        "i=0\nwhile [ $i -lt 4000 ]; do\n"
        f'  echo "token={TOKEN} and some padding"; i=$((i+1))\n'
        "done\nexec sleep 30\n",
    )
    process = subprocess.Popen(
        ["bash", "-c", _auggie_script()],
        cwd=repo.path,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,
    )
    try:
        deadline = time.monotonic() + 20
        while not any(p.stat().st_size for p in repo.staging()):
            assert time.monotonic() < deadline, "nothing was staged"
            time.sleep(0.02)
        os.killpg(process.pid, signal.SIGTERM)
        output, error = process.communicate(timeout=20)
    finally:
        if process.poll() is None:
            os.killpg(process.pid, signal.SIGKILL)
    assert process.returncode != 0
    assert not repo.spooled()
    assert not (repo.path / OUT / "auggie-raw-1.md").exists()
    _no_secret_left(repo, output + error)


@pytest.mark.skipif(shutil.which("jq") is None, reason="jq is not installed")
def test_auggie_review_unwrap_command_reads_the_raw_copy(repo, stand_in, tmp_path):
    findings = {"findings": [{"title": "x", "evidence": f"key = {TOKEN}"}]}
    envelope = tmp_path / "envelope.json"
    envelope.write_text(
        json.dumps(
            {"type": "result", "result": f"```json\n{json.dumps(findings)}\n```"}
        )
    )
    stand_in(
        "auggie",
        "echo 'Applying --max-turns override: 8 over agentMaxIterations=500'\n"
        "printf 'warning: slow index ' >&2\n"
        f"cat {shlex.quote(str(envelope))}\n",
    )
    done = _run(repo)
    assert done.returncode == 0, done.stderr
    (raw,) = repo.spooled()
    (line,) = [ln for ln in _text(AUGGIE).splitlines() if "jq -Rr " in ln]
    command = line.lstrip("> ").replace('"<raw copy>"', shlex.quote(str(raw)))
    parsed = subprocess.run(
        ["bash", "-c", command], capture_output=True, text=True, check=True
    )
    (finding,) = json.loads(parsed.stdout)["findings"]
    assert finding["evidence"] == "key = [redacted:github-token]"
    _no_secret_left(repo, done.stdout + done.stderr + parsed.stdout)


def test_troubleshoot_job_log_goes_to_the_spool_and_cards_point_at_it():
    text = _text("skills/sc-troubleshoot-protocol/SKILL.md")
    assert (
        "superclaude evidence capture --kind command --from "
        '"<output-dir>/job-<id>.log" --out "<output-dir>/job-<id>.md" --owner "<run>"'
        in text
    )
    assert "It moves the log into `.dev/evidence/<run>/`" in text
    assert "`<output-dir>/REPORT.md.draft`" in text
    card = _text("skills/sc-troubleshoot-protocol/refs/hypothesis-card-template.md")
    assert "`<output-dir>/job-<id>.md`" in card
    assert "`raw:` line, the pointer to the full log" in card
    assert "With no summary" in card
    # The agent file defines no job-log input, so the path goes into its prompt in words.
    (spawn,) = [
        ln
        for ln in text.splitlines()
        if "`evidence-validator`" in ln and "Task" in ln and "report_draft_path" in ln
    ]
    assert "write this sentence, with the real path, into the spawn prompt" in spawn
    assert "read that file wherever your instructions say to find `job-*.log`." in spawn
    assert "the copy named on the `raw:` line of `job-<id>.md`" in spawn
    assert "job_log_path" not in text


def test_post_release_transcript_goes_to_the_spool():
    text = _text("skills/sc-post-release-protocol/SKILL.md")
    assert (
        'superclaude evidence capture --kind transcript --from "<that file>" '
        '--out "<output-dir>/e2e-transcript.md" --owner "post-release-<version>"'
        in text
    )
    assert "`.dev/evidence/post-release-<version>/`" in text
    assert "under a file name that nothing in that folder has yet" in text
    assert "`post-release-report.md` + `post-release-manifest.json` written" in text
    report = _text("skills/sc-post-release-protocol/templates/post-release-report.md")
    assert "its `raw:` line (the pointer to the full copy)" in report
    assert "Never the full transcript" in report
