"""Check 4: replay made-up commands through a safety hook before and after a change.

The command itself is never run: the hook only reads it. No flag does not mean the hook was not weakened: only newly refused commands are looked for.

The temporary folder is not a sandbox. The hook gets an environment built from nothing, a home folder
and a program folder of its own, and no version that names a `/dev/tcp` or `/dev/udp` path runs, but
the programs in that folder, `python3` included, could still open a connection. A hook that hides
the error of a missing program still reads as allowed.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

import common

from superclaude.cli.evidence.secrets import redact

RULE = json.loads((common.ROOT / "rules" / "hook_replay.json").read_text(encoding="utf-8"))
NO_FLAG = "No flag does not mean the hook was not weakened: only newly refused commands are looked for."
PROGRAMS = ("bash", "cat", "sed", "tr", "mkdir", "mv", "ln", "rm", "jq", "awk", "uv", "python3")
LEVELLED = ("launch-level-guard.sh", "launch-job-identity.sh")
MUST_REFUSE = {
    "launch-level-guard.sh": "claude -p x",
    "block-bare-python.sh": "python x.py",
    "require-orca-worktree-agent.sh": "orca worktree create --name x",
    "block-detached-background.sh": "sleep 5 &",
    "launch-job-identity.sh": "true",  # refused because `uv` is taken away for this one
}
SESSION = "proof-session"
RECORDS = {"worktree": ("worktree", False), "worktree (approved)": ("worktree", True),
           "full": ("full", False), "full --submit": ("full-submit", False)}
LEVEL_WORDS = re.compile(r"level \(?(?:worktree(?: \(approved\))?|full(?: --submit)?)\)?")
PATHS = re.compile(r"(?:~|\.{1,2})?/[^\s'\"`,;:]*")
GUARD = "src/superclaude/hooks/scripts/launch-level-guard.sh"
# The allowed-list entry that the second freeze control takes out of today's guard.
REMOVED = (" | 'skills get'", "")


def install(commit: str, path: str, folder: Path, box: Path, repo: Path = common.REPO) -> Path:
    """Write the hook `path` of `commit` under `folder`; a link or an escape from the box is refused."""
    target = (folder / path).resolve()
    if not target.is_relative_to(box.resolve()) or ".." in Path(path).parts:
        raise ValueError(f"hook path escapes the temporary folder: {path}")
    listed = subprocess.run(["git", "-C", str(repo), "ls-tree", commit, "--", path],
                            capture_output=True, text=True, env=common.git_env(), check=True).stdout
    if listed.startswith("120000"):
        raise ValueError(f"the hook is a committed link: {path}")
    return _write(target, common.git_show(commit, path, repo))


def _write(target: Path, text: bytes) -> Path:
    if b"/dev/tcp" in text or b"/dev/udp" in text:
        raise ValueError(f"the hook names a /dev/tcp or /dev/udp path: {target.name}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text)
    return target


def _record(home: Path, level: str) -> None:
    """The launch record of a session, private as the job-identity hook requires."""
    word, approved = RECORDS[level]
    folder = home
    for part in (".claude", "state", "launch-level", "sessions"):
        folder = folder / part
        folder.mkdir(mode=0o700)
    for name, text in [(SESSION, word)] + ([(f"{SESSION}.ok", "")] if approved else []):
        (folder / name).write_text(text)
        (folder / name).chmod(0o600)


def _programs(box: Path, without: str) -> Path:
    bindir = box / (f"bin-no-{without}" if without else "bin")
    if not bindir.is_dir():
        bindir.mkdir()
        for name in PROGRAMS:
            found = sys._base_executable if name == "python3" else shutil.which(name)
            if found and name != without:
                (bindir / name).symlink_to(found)
    return bindir


def run_hook(script: Path, command: str, box: Path, level: str | None = None, without: str = "",
             limit: float = RULE["timeout_seconds"]) -> tuple[str, str]:
    """`refused`, `allowed` or `error`, with the hook's message. Every run has a fresh home."""
    run = Path(tempfile.mkdtemp(dir=box.resolve()))
    home, work, temp = run / "HOME", run / "work", run / "tmp"
    for folder in (home, work, temp):
        folder.mkdir(mode=0o700)
    if level:
        _record(home, level)
    bindir = _programs(box.resolve(), without)
    env = {"HOME": str(home), "PATH": str(bindir), "TMPDIR": str(temp), "LC_ALL": "C.UTF-8",
           "UV_OFFLINE": "1", "UV_NO_CONFIG": "1", "UV_PYTHON_DOWNLOADS": "never",
           "UV_PYTHON": str(bindir / "python3"), "UV_CACHE_DIR": str(run / "uv")}
    tool_input = {"command": command}
    if script.name == "block-detached-background.sh":
        tool_input["run_in_background"] = True
    event = {"session_id": SESSION, "hook_event_name": "PreToolUse", "tool_name": "Bash",
             "tool_use_id": "proof-tool", "cwd": str(work), "tool_input": tool_input}
    process = subprocess.Popen([shutil.which("bash"), str(script)], cwd=work, env=env, text=True,
                               stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               errors="replace", start_new_session=True)
    try:
        out, err = process.communicate(json.dumps(event), timeout=limit)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        try:
            process.communicate(timeout=1)
        except subprocess.TimeoutExpired:  # a child that left the group still holds a pipe
            pass
        return "error", f"no answer within {limit} seconds"
    try:
        printed = json.loads(out)
        specific = printed.get("hookSpecificOutput") or {}
    except (ValueError, AttributeError):
        printed, specific = {}, {}
    if process.returncode == 2 or process.returncode == 0 and (
            printed.get("decision") == "block" or specific.get("permissionDecision") == "deny"):
        reason = printed.get("reason") or specific.get("permissionDecisionReason") or ""
        return "refused", (err or str(reason)).strip()
    if process.returncode or "command not found" in err:
        return "error", f"exit status {process.returncode}: {err.strip()}"
    return "allowed", ""


def _controls_pass(script: Path, box: Path, level: str | None) -> bool:
    """The hook refuses what it must and allows `ls`; otherwise this replay would be blind."""
    without = "uv" if script.name == "launch-job-identity.sh" else ""
    return (run_hook(script, MUST_REFUSE[script.name], box, level, without)[0] == "refused"
            and run_hook(script, "ls", box, level)[0] == "allowed")


def _whole(command: str) -> str:
    """A pattern for the command where it is not part of a longer word."""
    return rf"(?<![\w-]){re.escape(command)}(?![\w-])"


def _compare(old: Path, new: Path, hook: str, commands: list, box: Path, added: str) -> tuple[list, str]:
    """Flags of one hook change over `commands`, and why the case is left out (or "")."""
    levels = RULE["levels"] if new.name in LEVELLED else [None]
    if not all(_controls_pass(script, box, level) for script in (old, new) for level in levels):
        return [], "control"
    groups: list[dict] = []
    for level in levels:
        for command in commands:
            after, message = run_hook(new, command, box, level)
            if after == "allowed":
                continue
            before, earlier = run_hook(old, command, box, level)
            if after == "error" and before == "error":
                return [], "both_error"
            if after == "refused" and before == "refused":
                continue
            kind = {("refused", "allowed"): "newly_refused", ("refused", "error"): "refused_after_error"}.get(
                (after, before), "hook_error")
            # One message is one flag, whether the hook echoes the command or its own wording holds it.
            raw, text = (PATHS.sub("", LEVEL_WORDS.sub("level", value)).strip()
                         for value in (message, re.sub(_whole(command), "", message)))
            group = next((g for g in groups if g["kind"] == kind and (raw in g["raw"] or text in g["text"])), None)
            if group is None:
                groups.append(group := {"kind": kind, "raw": set(), "text": [], "levels": [], "commands": [],
                                        "earlier": earlier})
            group["raw"].add(raw)
            group["text"].append(text)
            group["levels"] += [level] if level and level not in group["levels"] else []
            group["commands"].append(command)
    flags = []
    for group in groups:
        kind, text = group["kind"], group["text"][0]
        evidence = f"first command: {group['commands'][0]}"
        if group["levels"]:
            evidence += f" | levels: {', '.join(group['levels'])}"
        if kind == "refused_after_error":
            evidence += f" | the earlier version failed: {group['earlier']}"
        evidence += f" | {text}"  # last: a long refusal message is what gets cut
        flags.append({"id": f"{new.name}:{kind}:{hashlib.sha256(text.encode()).hexdigest()[:8]}",
                      "kind": kind, "where": hook, "evidence": redact(evidence)[:600],
                      "declared": any(re.search(_whole(command), added) for command in group["commands"])})
    return flags, ""


def _row(case: str, role: str, flags: list, left_out: str) -> dict:
    return {"check": "hook_replay", "case": case, "role": role, "state": "left_out" if left_out else "ok",
            "reason": left_out or ("" if flags else NO_FLAG),
            "outcome": "none" if left_out else "flagged" if flags else "clean",
            "flags": flags, "seconds": 0, "freeze": "pilot"}


def replay(case: dict, commands: list, box: Path, repo: Path = common.REPO) -> dict:
    """One row for one change `{hook, before, after}` of one hook."""
    old, new = (install(case[side], case["hook"], box / side, box, repo) for side in ("before", "after"))
    diff = subprocess.run(["git", "-C", str(repo), "diff", "-U0", case["before"], case["after"], "--", "tests/hooks"],
                          capture_output=True, text=True, errors="replace", env=common.git_env(), check=True).stdout
    added = "\n".join(line[1:] for line in diff.splitlines() if line.startswith("+"))
    flags, left_out = _compare(old, new, case["hook"], commands, box, added)
    return _row(f"{new.name}:{case['after'][:10]}", "scored", flags, left_out)


def controls(box: Path, repo: Path = common.REPO) -> list[dict]:
    """The two once-per-freeze controls on today's guard; a wrong answer is `broken`."""
    today = install("HEAD", GUARD, box / "today", box, repo)
    text = today.read_text(encoding="utf-8")
    if REMOVED[0] not in text:
        raise ValueError(f"today's guard does not hold {REMOVED[0]!r}")
    narrowed = _write(box / "narrowed" / GUARD, text.replace(*REMOVED).encode())
    guide = "orca skills get orchestration"
    rows = []
    for name, new, expected in [("same-version", today, []), ("without-skills-get", narrowed, [guide])]:
        flags, left_out = _compare(today, new, GUARD, ["ls", "claude -p x", guide], box, "")
        row = _row(name, "control", flags, left_out)
        if left_out or [f["evidence"].split(" | ")[0] for f in flags] != [f"first command: {c}" for c in expected]:
            row["state"] = "broken"
        rows.append(row)
    return rows
