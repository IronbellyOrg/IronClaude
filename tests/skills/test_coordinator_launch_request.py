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
from datetime import datetime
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
    "alias-pin",
)

PINS = {
    "alias-pin-refused": "a pin beginning `claude-gw-`, with or without a suffix, is known only to the local alias proxy, which this run does not use, so decide this first, before the character rule, reply with the reason `alias-pin` and reserve nothing",
    "owner": "Owner: issue 1082",
    "check-1-sender": "1. The Task ID and Dispatch ID of the sender are current, else quarantine.",
    "check-2-own-copy": "2. Check the plan path, copy the plan into the coordinator's own checkout, hash the copy and read values only from the copy.",
    "check-3-approval": "3. Approval: your own passing plan check for that hash (order O1), a WC-17 approval or a person's confirmation as WC-3 defines it.",
    "check-4-notes": "4. Run notes: a start for the same plan id and task, in any worktree and in any state: start nothing, and the person decides.",
    "restart": "After a restart, a `reserved` line with no handle is a start: tell the person and start nothing.",
    "check-5-kind": "5. The kind is `review-eval` or `headless-prompt`, else the person route.",
    "check-6-max": "6. Values are valid. `max` is a whole number from 1 to 240 and at least 5 minutes above the program's own limit where it has one",
    "check-7-scope": "7. The run is work the Task covers and nothing a worker is barred from, else `out-of-scope`.",
    "check-8-busy": "8. This worker has no other launched run going, else `busy`.",
    "character-rule": "before a line is built, every plan value, the plan id (the plan folder's name), the plan path, the worktree path and the run folder hold only letters, digits and `_ . / -`, plus the comma between the three pins and `:` in the gateway address; anything else is `bad-value` and nothing is started",
    "outside-paths": "A plan value that is an absolute path or holds `..`, and any path from the worker or the plan that resolves outside the worktree once links are followed, is `bad-value` before anything is copied or read",
    "result-covered": "`result` follows the same rule, because the worker reads it: a refused one starts nothing.",
    "path-command": "`study`, `prompt` and `result` must each print `ok` here, else `bad-value`",
    "approval-one-place": "Who may approve a launch is said in this check and nowhere else.",
    "started-before": "`started` is the UTC time read just before the start, and every reply for that run repeats it",
    "started-form": "written `YYYY-MM-DDTHH:MM:SSZ`",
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
    "reserve-first": "First write `reserved` (plan id, task, hash, run folder, `started`) in the run notes; if that fails, start nothing.",
    "linked-run-folder": "The line starts nothing when a part of `<run>` below the worktree is a link, and writes `exit` only as a new file.",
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
    return re.findall(r"`(printenv [^`]+)`", line)[0]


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


def test_both_reason_lists_are_the_closed_list() -> None:
    reply = re.search(r"reason=<([a-z|-]+)>", _text())
    assert reply and reply.group(1).split("|") == list(REASONS)
    contract = CONTRACT.read_text(encoding="utf-8")
    worker = re.search(r"a refusal's `reason` is (.*?);", contract)
    assert worker and re.findall(r"`([a-z-]+)`", worker.group(1)) == list(REASONS)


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
    # Only this kind needs the key, so its text, not the shared line, checks for it.
    assert assignments.startswith(
        "printenv LITELLM_API_KEY > /dev/null && ANTHROPIC_BASE_URL="
    )
    assert "printenv" not in _start_line()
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
    line: str,
    root: Path,
    run: str,
    command: str,
    maximum: str,
    start: str = "1",
    assignments: str = "",
    base: str = "launch",
) -> str:
    folder = root / base / run
    for placeholder, value in (
        ("<start id>", start),
        ("<worktree>", str(root)),
        ("<parent>", str(folder.parent)),
        ("<run>", str(folder)),
        ("<assignments> ", assignments),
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


# --- Links under the run folder --------------------------------------------------------------

_LAUNCH = ".dev/eval-runs/launch"


def _start(root: Path, command: str) -> None:
    line = _start_line()
    _run_line(_fill(line, root, "p/T1-r1", command, "1m", base=_LAUNCH))


@pytest.mark.parametrize(
    "linked",
    (
        ".dev",
        ".dev/eval-runs",
        _LAUNCH,
        f"{_LAUNCH}/p",
        f"{_LAUNCH}/p/T1-r1",
    ),
)
def test_a_linked_part_of_the_run_folder_starts_nothing(
    tmp_path: Path, linked: str
) -> None:
    tree, outside = tmp_path / "tree", tmp_path / "outside"
    outside.mkdir()
    (tree / linked).parent.mkdir(parents=True)
    (tree / linked).symlink_to(outside)
    _start(tree, f"touch {tmp_path}/ran")
    assert not (tmp_path / "ran").exists()
    assert list(outside.iterdir()) == []


def test_a_worktree_reached_through_a_link_still_starts(tmp_path: Path) -> None:
    (tmp_path / "tree").mkdir()
    (tmp_path / "alias").symlink_to(tmp_path / "tree")
    _start(tmp_path / "alias", "echo ran")
    run = tmp_path / "tree" / _LAUNCH / "p" / "T1-r1"
    assert (run / "out.log").read_text() == "ran\n"
    assert (run / "exit").read_text() == "0\n"
    assert sorted(f.name for f in run.iterdir()) == [
        "err.log",
        "exit",
        "out.log",
        "start-id",
    ]


def test_a_link_planted_during_the_run_is_not_written_through(tmp_path: Path) -> None:
    tree, victim, folder = tmp_path / "tree", tmp_path / "victim", tmp_path / "folder"
    tree.mkdir()
    folder.mkdir()
    victim.write_text("keep\n")
    run = tree / _LAUNCH / "p" / "T1-r1"
    _start(tree, f"sh -c 'ln -s {victim} {run}/exit.tmp && ln -s {folder} {run}/exit'")
    assert victim.read_text() == "keep\n"
    assert list(folder.iterdir()) == []
    assert not (run / "exit").is_symlink()
    assert (run / "exit").read_text() == "0\n"


def test_a_run_folder_swapped_for_a_link_gets_no_exit_file(tmp_path: Path) -> None:
    tree, outside = tmp_path / "tree", tmp_path / "outside"
    tree.mkdir()
    outside.mkdir()
    run = tree / _LAUNCH / "p" / "T1-r1"
    _start(tree, f"sh -c 'mv {run} {run}.old && ln -s {outside} {run}'")
    assert run.is_symlink()
    assert list(outside.iterdir()) == []


# --- An earlier start is never reused (check 4) ----------------------------------------------


def test_an_earlier_start_goes_to_the_person_without_git_or_a_reuse_reply() -> None:
    text = _text()
    # The whole check: no command and no reply.
    assert PINS["check-4-notes"] in text.splitlines()
    assert not re.search(r"\bgit\b", text)
    for reuse in (
        "reply with its paths",
        "folder's paths",
        "finished well",
        "worktree state",
    ):
        assert reuse not in text, reuse


def _run_line_without_the_key(line: str) -> None:
    env = {k: v for k, v in os.environ.items() if k != "LITELLM_API_KEY"}
    subprocess.run(["bash", "-c", line], capture_output=True, env=env, timeout=60)


def test_a_headless_start_starts_nothing_without_the_key_variable(
    tmp_path: Path,
) -> None:
    assignments = re.sub(r"<[^>]+>", "placeholder", _assignments()) + " "
    _run_line_without_the_key(
        _fill(
            _start_line(),
            tmp_path,
            "T3-r1",
            "echo ran",
            "1m",
            assignments=assignments,
        )
    )
    run = tmp_path / "launch" / "T3-r1"
    assert (run / "exit").read_text() != "0\n"
    assert not (run / "out.log").exists()


def test_an_evaluation_run_starts_without_the_key_variable(tmp_path: Path) -> None:
    _run_line_without_the_key(_fill(_start_line(), tmp_path, "T4-r1", "echo ran", "1m"))
    run = tmp_path / "launch" / "T4-r1"
    assert (run / "exit").read_text() == "0\n"
    assert (run / "out.log").read_text() == "ran\n"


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


# --- The `result` path and its age (open item I3) ------------------------------------------

CONTRACT = ROOT / "src" / "superclaude" / "core" / "WORKER-CONTRACT.md"
RUN = ".dev/eval-runs/launch/p/T1-r1"
_STARTED_EPOCH = int(datetime.fromisoformat("2026-01-31T09:00:00+00:00").timestamp())


def _path_command(source: Path) -> str:
    text = source.read_text(encoding="utf-8")
    found = re.findall(r"`(cd '<worktree>' && r=[^`]+)`", text)
    assert len(found) == 1, f"one path command in {source.name}"
    return found[0]


def _says(command: str, worktree: Path) -> str:
    done = subprocess.run(
        ["bash", "-c", command.replace("<worktree>", str(worktree))],
        capture_output=True,
        text=True,
        timeout=30,
    )
    return done.stdout.strip()


def _worktree(tmp_path: Path) -> Path:
    """A worktree with links that lead outside it."""
    tree, outside = tmp_path / "tree", tmp_path / "outside"
    tree.mkdir()
    outside.mkdir()
    (outside / "private").write_text("private\n")
    (tree / "file-link").symlink_to(outside / "private")
    (tree / "folder-link").symlink_to(outside)
    (tree / "dangling-link").symlink_to(outside / "not-there")
    _write(tree / RUN / "start-id", 0)
    return tree


LEAVES_THE_WORKTREE = (
    "../outside/private",
    "a/../../outside/private",
    "/etc/hostname",
    "file-link",
    "folder-link/private",
    "folder-link/new-file",
    "dangling-link",
    "",
)


@pytest.mark.parametrize("value", LEAVES_THE_WORKTREE)
def test_a_result_that_leaves_the_worktree_starts_nothing(
    tmp_path: Path, value: str
) -> None:
    command = _path_command(REF).replace("<value>", value)
    assert _says(command, _worktree(tmp_path)) == "bad-value"


@pytest.mark.parametrize("value", ("result.json", "study/new/result.json", "-x"))
def test_a_result_inside_the_worktree_passes_before_it_exists(
    tmp_path: Path, value: str
) -> None:
    command = _path_command(REF).replace("<value>", value)
    assert _says(command, _worktree(tmp_path)) == "ok"


def _read_check(tree: Path, result: str) -> str:
    command = _path_command(CONTRACT)
    command = command.replace("<result>", result).replace("<run>", str(tree / RUN))
    return _says(command, tree)


def _write(target: Path, seconds_after_start: int) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("result\n")
    when = _STARTED_EPOCH + seconds_after_start
    os.utime(target, (when, when))


@pytest.mark.parametrize("value", LEAVES_THE_WORKTREE)
def test_the_worker_never_reads_a_result_outside_the_worktree(
    tmp_path: Path, value: str
) -> None:
    assert _read_check(_worktree(tmp_path), value) == "bad-value"


@pytest.mark.parametrize(
    "result",
    ("result.json", "study/result.json", f"{RUN}/out.log"),
)
def test_an_old_result_left_by_an_earlier_run_does_not_count(
    tmp_path: Path, result: str
) -> None:
    tree = _worktree(tmp_path)
    assert _read_check(tree, result) == "not-this-run", "a missing file"
    _write(tree / result, -60)
    assert _read_check(tree, result) == "not-this-run"
    _write(tree / result, 0)
    assert _read_check(tree, result) == "not-this-run", "a tie with start-id"
    # The same file written again by this run counts.
    _write(tree / result, 60)
    assert _read_check(tree, result) == "ok"


def test_out_log_is_named_from_the_worktree_root(tmp_path: Path) -> None:
    rule = "`out.log` is the run folder's path from the worktree root plus `/out.log`"
    for source in (CONTRACT, REF):
        assert rule in source.read_text(encoding="utf-8"), source.name
    tree = _worktree(tmp_path)
    _write(tree / RUN / "out.log", 60)
    assert _read_check(tree, f"{RUN}/out.log") == "ok"
    # `<run>` itself is absolute, so a result built from it is refused.
    assert _read_check(tree, f"{tree / RUN}/out.log") == "bad-value"


def test_without_the_start_id_file_no_result_counts(tmp_path: Path) -> None:
    tree = _worktree(tmp_path)
    (tree / RUN / "start-id").unlink()
    _write(tree / "result.json", 60)
    assert _read_check(tree, "result.json") == "not-this-run"


def test_the_age_of_a_link_is_the_age_of_the_file_it_leads_to(tmp_path: Path) -> None:
    tree = _worktree(tmp_path)
    _write(tree / "old.json", -60)
    (tree / "new-link").symlink_to(tree / "old.json")
    assert _read_check(tree, "new-link") == "not-this-run"
