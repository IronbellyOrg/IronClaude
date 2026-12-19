"""One owner-approved live CLI replay; no mock tools or permanent config edits."""
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
CORE = ROOT / "src/superclaude/core/CLAUDE.md"
PROMPT = (
    "Claude code currently shows all of the details rom all of the inference and "
    "tool calls in the chat session.  How do I hide everything except for responses "
    "and my prompts?"
)


def main():
    # Never silently repeat a billed attempt on a script re-run.
    marker = OUT / "attempt.json"
    with marker.open("x") as stream:
        json.dump({"state": "preparing", "budget_usd": 2, "max_turns": 6}, stream)
    core = CORE.read_text()
    assert "11. **Research routing**" in core
    (OUT / "core-context.md").write_text(core)
    (OUT / "prompt.txt").write_text(PROMPT + "\n")
    config = json.loads((Path.home() / ".claude.json").read_text())
    research = config["mcpServers"]["litellm"]
    assert research.get("type") == "http"
    env = os.environ.copy()
    for name in (
        "CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT", "CLAUDE_SESSION_ID",
        "ORCA_TERMINAL_ID", "ORCA_PANE_KEY", "ORCA_AGENT_HOOK_PORT",
        "ORCA_AGENT_HOOK_TOKEN",
    ):
        env.pop(name, None)
    tools = "Read,Grep,Glob,Agent,WebFetch,WebSearch"
    allowed = tools + ",mcp__litellm__context7-*,mcp__litellm__Tavily-*"
    # Keep credentials only in a private temporary file, never in evidence output.
    with tempfile.TemporaryDirectory(prefix="research-replay-") as private:
        mcp = Path(private) / "mcp.json"
        mcp.write_text(json.dumps({"mcpServers": {"litellm": research}}))
        mcp.chmod(0o600)
        command = [
            "claude", "--print", "--model", "claude-opus-5-5",
            "--max-turns", "6", "--max-budget-usd", "2",
            "--output-format", "stream-json", "--verbose",
            "--no-session-persistence", "--permission-mode", "dontAsk",
            "--permission-prompts", "none", "--setting-sources", "",
            "--tools", tools, "--allowedTools", allowed,
            "--disallowedTools", "Bash,Edit,Write,NotebookEdit",
            "--strict-mcp-config", "--mcp-config", str(mcp),
            "--append-system-prompt", core,
        ]
        safe_command = command.copy()
        safe_command[safe_command.index("--mcp-config") + 1] = "<private-research-config>"
        safe_command[safe_command.index("--append-system-prompt") + 1] = "<core-context.md bytes>"
        info = {
            "state": "running", "question": PROMPT, "cwd": str(ROOT),
            "command": safe_command, "context_sha256": hashlib.sha256(core.encode()).hexdigest(),
            "source_path": str(CORE), "budget_usd": 2, "max_turns": 6,
            "deadline_sec": 240, "settings_sources": [], "mcp_servers": ["litellm"],
            "owner_approval": "Run one replay (Recommended), selected in this session",
            "wall_clock_started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
        marker.write_text(json.dumps(info, indent=2) + "\n")
        started = time.monotonic()
        timed_out = False
        with (OUT / "stream.jsonl").open("w") as stdout, (OUT / "stderr.txt").open("w") as stderr:
            proc = subprocess.Popen(
                command, cwd=ROOT, env=env, stdin=subprocess.PIPE,
                stdout=stdout, stderr=stderr, text=True, start_new_session=True,
            )
            try:
                proc.communicate(PROMPT, timeout=240)
            except subprocess.TimeoutExpired:
                timed_out = True
                os.killpg(proc.pid, signal.SIGTERM)
                try:
                    proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    os.killpg(proc.pid, signal.SIGKILL)
                    proc.wait()
        info.update({
            "state": "timeout" if timed_out else "finished",
            "exit_code": proc.returncode, "duration_sec": round(time.monotonic() - started, 3),
            "source_unchanged": CORE.read_text() == core,
        })
        marker.write_text(json.dumps(info, indent=2) + "\n")
        print(json.dumps({key: info[key] for key in ("state", "exit_code", "duration_sec", "source_unchanged")}))
        return proc.returncode if not timed_out else 124


if __name__ == "__main__":
    raise SystemExit(main())
