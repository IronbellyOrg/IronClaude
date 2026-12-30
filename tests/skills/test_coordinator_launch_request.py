"""The coordinator's launch-request steps (issue 1082, `refs/launch-request.md`).

Text pins, each with a removal check, and runs of the ref's own start line and address
commands in a temporary folder with a harmless program. Nothing here starts Claude or Orca.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = ROOT / "src" / "superclaude" / "skills" / "sc-coordinator-protocol"
REF = SKILL_DIR / "refs" / "launch-request.md"

REASONS = (
    "bad-value",
    "not-in-plan",
    "not-approved",
    "out-of-scope",
    "busy",
    "start-failed",
)

PINS = {
    "owner": "Owner: issue 1082",
    "check-1-sender": "1. The Task ID and Dispatch ID of the sender are current, else quarantine.",
    "check-2-own-copy": "2. Check the plan path, copy the plan into the coordinator's own checkout, hash the copy and read values only from the copy.",
    "check-3-approval": "3. Approval: your own passing plan check for that hash (order O1), a WC-17 approval or a person's confirmation as WC-3 defines it.",
    "check-4-notes": "4. Run notes: a start for the same plan id and task, in any worktree.",
    "check-5-kind": "5. The kind is `review-eval` or `headless-prompt`, else the person route.",
    "check-6-max": "6. Values are valid. `max` is a whole number from 1 to 240 and at least 5 minutes above the program's own limit where it has one",
    "check-7-scope": "7. The run is work the Task covers and nothing a worker is barred from, else `out-of-scope`.",
    "check-8-busy": "8. This worker has no other launched run going, else `busy`.",
    "character-rule": "before a line is built, every plan value, the plan id (the plan folder's name), the plan path, the worktree path and the run folder hold only letters, digits and `_ . / -`, plus the comma between the three pins and `:` in the gateway address; anything else is `bad-value` and nothing is started",
    "outside-paths": "A plan value that is an absolute path or holds `..`, and any path from the worker or the plan that resolves outside the worktree once links are followed, is `bad-value` before anything is copied or read",
    "result-exempt": "That refusal does not cover the `result` value, which you only report and never open or copy",
    "plan-path-first": "The plan path is copied only when it resolves to a plan file `.dev/tasks/to-do/<id>/<id>.md` inside the worktree and passes the character rule; otherwise it is `bad-value` and nothing is copied",
    "never-passed": "Never pass `--upstream`, `--private`, `--probes-dir`, `--public-dir` or `--repo`.",
    "real-program": "`<claude>` is the real program, resolved at start time and confirmed not to be the `ccsession` wrapper",
    "prompt-copy": "read that copy in full, refuse it (`out-of-scope`) when it asks for more than the plan task says, and feed that copy to standard input",
    "trial-route": "Until that line holds the date and program version of a passed trial, `headless-prompt` takes the person route.",
    "address-order": "Take the first that is set: `GW_PROXY_UPSTREAM`, else `ANTHROPIC_BASE_URL` in the env block of the user settings file, else `CCSESSION_GATEWAY_URL`.",
    "address-never-printed": "Never print an address that holds a user name or password",
    "address-one-entry": "Settings entry only, never the whole file",
    "address-accepted": "Accept any https address, and plain http only to `localhost` or an IPv4 address in 127.0.0.0/8, 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 or 100.64.0.0/10, never another host name.",
    "address-refused": "A refused address, a user name or password in it, or no confirmed address: the person route.",
    "lock": "`mkdir` without `-p` is the lock",
    "reserve-first": "First write `reserved` (plan id, task, hash, run folder) in the run notes; if that fails, start nothing.",
    "folder-check": "Confirm the run folder within 30 seconds; if absent, reply `uncertain`, tell the person and never resend.",
    "no-old-folder": "If `<run>` already exists, start nothing: the person decides.",
    "own-folder": "It counts as absent unless `<run>/start-id` holds this start's `<start id>`",
    "r2": "`r2` is only for a run known to have ended.",
    "no-unfinished-plan": "is never given the plan of an unfinished or archived implement run",
    "pin-suffix": "Write each pin without its `[...]` suffix.",
    "pinned-model": "--print --model opus",
}

# A duration or a wake-up written close to the reply a worker waits for.
_WAIT = r"(?:\b(?:\d+|one|two|three|four|five|ten|fifteen|thirty|an)[\s-]*(?:secs?|seconds?|mins?|minutes?|hrs?|hours?)\b|\bwakes?\b|\bwoken\b)"
_REPLIER = r"\b(?:reply|replies|answers?|coordinator)\b"
_REPLY_TIMING_RE = re.compile(
    rf"{_REPLIER}.{{0,40}}{_WAIT}|{_WAIT}.{{0,40}}{_REPLIER}", re.IGNORECASE
)


def _text() -> str:
    return REF.read_text(encoding="utf-8")


def _check_pins(text: str) -> None:
    for name, phrase in PINS.items():
        assert phrase in text, f"launch-request.md lacks {name}: {phrase!r}"


def _timing_claims(text: str) -> list[str]:
    return [c for c in re.split(r"[.;\n]", text) if _REPLY_TIMING_RE.search(c)]


def _start_line() -> str:
    blocks = re.findall(r"^```bash\n(.*?)^```$", _text(), re.M | re.S)
    assert len(blocks) == 1, "one start line"
    lines = blocks[0].splitlines()
    assert len(lines) == 1, "the start line is one line"
    return lines[0]


def _assignments() -> str:
    line = next(ln for ln in _text().splitlines() if ln.startswith("`<assignments>`"))
    return re.findall(r"`(ANTHROPIC_BASE_URL=[^`]+)`", line)[0]


def _address_command(start: str) -> str:
    for line in _text().splitlines():
        found = re.search(rf"`({re.escape(start)}[^`]*)`", line)
        if found:
            return found.group(1)
    raise AssertionError(f"no {start!r} command in the ref")


def test_the_ref_is_short_and_pinned() -> None:
    text = _text()
    assert len(text.splitlines()) <= 60
    assert text.startswith("# ")
    _check_pins(text)
    assert "Headless trial: passed 2026-12-30, Claude Code 2.1.358" in text.splitlines()
    assert "src/superclaude" not in text


@pytest.mark.parametrize("name", sorted(PINS))
def test_removing_a_pinned_rule_fails(name: str) -> None:
    text = _text()
    assert text.count(PINS[name]) == 1, "a pin names one place"
    with pytest.raises(AssertionError, match="launch-request.md lacks"):
        _check_pins(text.replace(PINS[name], ""))


def test_the_eight_checks_stand_in_order() -> None:
    numbers = re.findall(r"^(\d+)\. ", _text(), re.M)
    assert numbers == [str(n) for n in range(1, 9)]


def test_the_ref_names_both_kinds_their_values_reasons_and_replies() -> None:
    text = _text()
    for word in ("`review-eval`", "`headless-prompt`"):
        assert word in text
    for name in (
        "engine=decide",
        "sub=<calibrate|run|judge>",
        "study=<folder>",
        "engine=grader-eval",
        "sub=<preflight|run>",
        "stage=<gold|h1|h2>",
        "prompt=<file>",
        "pins=<opus id>,<sonnet id>,<haiku id>",
        "result=<file>",
    ):
        assert name in text, name
    for reason in REASONS:
        assert reason in text, reason
    for reply in ("launch started; ", "launch refused; ", "launch uncertain; "):
        assert f"`{reply}" in text, reply


def test_the_evaluation_and_headless_commands() -> None:
    text = _text()
    assert "uv run superclaude review decide eval <sub> --study <study>" in text
    assert "uv run superclaude review grader-eval preflight --output <run>/" in text
    assert "uv run superclaude review grader-eval run --stage <stage>" in text
    headless = next(ln for ln in text.splitlines() if ln.startswith("- `<claude>"))
    for flag in (
        "--print",
        "--setting-sources user",
        "--strict-mcp-config",
        "--tools Read,Grep,Glob",
    ):
        assert flag in headless, flag
    for flag in ("--dangerously-skip-permissions", "--permission-mode"):
        assert flag not in text, flag


def test_the_headless_line_sets_the_address_before_the_key() -> None:
    assignments = _assignments()
    assert assignments.index("ANTHROPIC_BASE_URL=") < assignments.index(
        "ANTHROPIC_AUTH_TOKEN="
    )
    # The key is shown only as the name of the variable that holds it.
    assert 'ANTHROPIC_AUTH_TOKEN="$LITELLM_API_KEY"' in assignments


def test_the_ref_states_no_wait_time_for_the_reply() -> None:
    assert _timing_claims(_text()) == []
    for added in (
        "The coordinator replies within 5 minutes.",
        "The reply comes within five minutes.",
        "An idle coordinator is woken by the ask.",
    ):
        assert _timing_claims(f"{_text()}\n{added}"), added


def _fill(
    line: str, root: Path, run: str, command: str, maximum: str, start: str = "1"
) -> str:
    for placeholder, value in (
        ("<start id>", start),
        ("<worktree>", str(root)),
        ("<parent>", str(root / "launch")),
        ("<run>", str(root / "launch" / run)),
        ("<assignments> ", ""),
        ("<max>m", maximum),
        ("<command>", command),
        ("<input>", "/dev/null"),
    ):
        assert placeholder in line, placeholder
        line = line.replace(placeholder, value)
    return line


def _run_line(line: str) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "LITELLM_API_KEY": "placeholder-for-test"}
    return subprocess.run(
        ["bash", "-c", line], capture_output=True, text=True, env=env, timeout=60
    )


def test_the_start_line_writes_the_exit_file_last_and_locks_the_run(
    tmp_path: Path,
) -> None:
    line = _start_line()
    run = tmp_path / "launch" / "T1-r1"
    # The harmless program fails if the exit file is there before it ends.
    command = f"sh -c 'test ! -e {run}/exit && echo ran'"
    _run_line(_fill(line, tmp_path, "T1-r1", command, "1m"))
    assert (run / "out.log").read_text() == "ran\n"
    assert (run / "exit").read_text() == "0\n"
    assert not (run / "exit.tmp").exists()
    # A second start of the same attempt runs nothing and leaves the record alone.
    _run_line(_fill(line, tmp_path, "T1-r1", "echo again", "1m"))
    assert (run / "out.log").read_text() == "ran\n"


def test_a_start_into_an_existing_run_folder_leaves_the_first_start_id(
    tmp_path: Path,
) -> None:
    run = tmp_path / "launch" / "T1-r1"
    _run_line(_fill(_start_line(), tmp_path, "T1-r1", "echo first", "1m", "111"))
    assert (run / "start-id").read_text() == "111\n"
    # A later start finds the folder: its own id never appears, so it is not `started`.
    _run_line(_fill(_start_line(), tmp_path, "T1-r1", "echo second", "1m", "222"))
    assert (run / "start-id").read_text() == "111\n"
    assert (run / "out.log").read_text() == "first\n"


def test_a_run_over_its_limit_leaves_exit_code_124(tmp_path: Path) -> None:
    line = _fill(_start_line(), tmp_path, "T2-r1", "sleep 30", "0.02m")
    _run_line(line)
    assert (tmp_path / "launch" / "T2-r1" / "exit").read_text() == "124\n"


def test_the_start_line_starts_nothing_without_the_key_variable(tmp_path: Path) -> None:
    line = _fill(_start_line(), tmp_path, "T3-r1", "echo ran", "1m")
    env = {k: v for k, v in os.environ.items() if k != "LITELLM_API_KEY"}
    subprocess.run(["bash", "-c", line], capture_output=True, env=env, timeout=60)
    run = tmp_path / "launch" / "T3-r1"
    assert (run / "exit").read_text() != "0\n"
    assert not (run / "out.log").exists()


# (address, what the command may print). A refused address is never printed.
ADDRESSES = (
    ("https://gateway.example:4000/v1", "https://gateway.example:4000/v1"),
    ("https://user:placeholder@gateway.example", "refused"),
    ("https://gateway.example/?key=placeholder", "refused"),
    ("https://gateway.example\nsecond", "refused"),
    ("https://user:placeholder\n@gateway.example", "refused"),
    ("https://gateway.example\nhttps://user:placeholder@gateway.example", "refused"),
    ("ftp://gateway.example", "refused"),
)


@pytest.mark.skipif(shutil.which("jq") is None, reason="jq is not installed")
@pytest.mark.parametrize("address, printed", ADDRESSES)
def test_the_settings_command_never_prints_an_address_with_a_password(
    tmp_path: Path, address: str, printed: str
) -> None:
    settings = {"env": {"ANTHROPIC_BASE_URL": address, "OTHER": "placeholder-other"}}
    (tmp_path / "settings.json").write_text(json.dumps(settings))
    done = subprocess.run(
        ["bash", "-c", _address_command("jq -r '.env")],
        capture_output=True,
        text=True,
        env={**os.environ, "CLAUDE_CONFIG_DIR": str(tmp_path)},
        timeout=30,
    )
    assert done.stdout.strip() == printed
    if printed == "refused":
        assert "placeholder" not in done.stdout + done.stderr
    assert "placeholder-other" not in done.stdout + done.stderr


def _variable_result(address: str | None) -> str:
    env = {k: v for k, v in os.environ.items() if k != "GW_PROXY_UPSTREAM"}
    if address is not None:
        env["GW_PROXY_UPSTREAM"] = address
    done = subprocess.run(
        ["bash", "-c", _address_command("jq -rn 'env.GW_PROXY_UPSTREAM")],
        capture_output=True,
        text=True,
        env=env,
        timeout=30,
    )
    if address is not None and "placeholder" in address:
        assert "placeholder" not in done.stdout + done.stderr
    return done.stdout.strip()


@pytest.mark.skipif(shutil.which("jq") is None, reason="jq is not installed")
@pytest.mark.parametrize("address, printed", ADDRESSES)
def test_the_variable_command_never_prints_an_address_with_a_password(
    address: str, printed: str
) -> None:
    assert _variable_result(address) == printed


@pytest.mark.skipif(shutil.which("jq") is None, reason="jq is not installed")
def test_an_unset_or_empty_address_variable_prints_nothing() -> None:
    assert _variable_result(None) == ""
    assert _variable_result("") == ""
