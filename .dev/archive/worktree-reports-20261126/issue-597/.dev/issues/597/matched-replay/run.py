"""Two controlled live CLI sessions, differing only in research-routing rule 11."""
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
MODEL = "claude-sonnet-5-5"  # Matches the recovered original parent model; never defaults to Opus.


def run_case(name, context, prompt, mcp, env):
    case = OUT / name
    case.mkdir(exist_ok=True)
    marker = case / "attempt.json"
    with marker.open("x") as stream:
        json.dump({"state": "preparing"}, stream)
    (case / "core-context.md").write_text(context)
    tools = "Read,Grep,Glob,Agent,WebFetch,WebSearch"
    allowed = tools + ",mcp__litellm__context7-*,mcp__litellm__Tavily-*"
    command = [
        "claude", "--print", "--model", MODEL,
        "--max-turns", "6", "--max-budget-usd", "1",
        "--output-format", "stream-json", "--verbose",
        "--no-session-persistence", "--permission-mode", "dontAsk",
        "--permission-prompts", "none", "--setting-sources", "",
        "--tools", tools, "--allowedTools", allowed,
        "--disallowedTools", "Bash,Edit,Write,NotebookEdit",
        "--strict-mcp-config", "--mcp-config", str(mcp),
        "--append-system-prompt", context,
    ]
    safe = command.copy()
    safe[safe.index("--mcp-config") + 1] = "<private identical research config>"
    safe[safe.index("--append-system-prompt") + 1] = "<case core-context.md bytes>"
    info = {
        "case": name, "state": "running", "model_requested": MODEL,
        "command": safe, "cwd": str(ROOT), "budget_usd": 1, "max_turns": 6,
        "context_sha256": hashlib.sha256(context.encode()).hexdigest(),
        "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
        "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    marker.write_text(json.dumps(info, indent=2) + "\n")
    started = time.monotonic()
    timeout = False
    with (case / "stream.jsonl").open("w") as stdout, (case / "stderr.txt").open("w") as stderr:
        proc = subprocess.Popen(command, cwd=ROOT, env=env, stdin=subprocess.PIPE,
                                stdout=stdout, stderr=stderr, text=True, start_new_session=True)
        try:
            proc.communicate(prompt, timeout=240)
        except subprocess.TimeoutExpired:
            timeout = True
            os.killpg(proc.pid, signal.SIGTERM)
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
    info.update(state="timeout" if timeout else "finished", exit_code=proc.returncode,
                duration_sec=round(time.monotonic() - started, 3))
    marker.write_text(json.dumps(info, indent=2) + "\n")
    print(json.dumps({k: info[k] for k in ("case", "state", "exit_code", "duration_sec")}), flush=True)
    return 124 if timeout else proc.returncode


def main():
    with (OUT / "started.json").open("x") as stream:
        json.dump({"owner_request": "perform same-model before/after", "model": MODEL,
                   "maximum_paid_sessions": 2, "per_session_budget_usd": 1}, stream)
    source = ROOT / "src/superclaude/core/CLAUDE.md"
    after = source.read_text()
    baseline = subprocess.run(["git", "show", "HEAD:src/superclaude/core/CLAUDE.md"],
                              cwd=ROOT, check=True, text=True, capture_output=True).stdout
    rule = next(line for line in after.splitlines() if line.startswith("11. **Research routing**"))
    assert after.count(rule) == 1
    assert after.replace(rule + "\n", "", 1) == baseline, "Unexpected source difference beyond rule 11"
    assert "opus" not in MODEL.lower()
    prompt = (OUT.parent / "live-replay/prompt.txt").read_text().rstrip("\n")
    (OUT / "prompt.txt").write_text(prompt + "\n")
    (OUT / "changed-rule.txt").write_text(rule + "\n")
    config = json.loads((Path.home() / ".claude.json").read_text())
    research = config["mcpServers"]["litellm"]
    assert research.get("type") == "http"
    env = os.environ.copy()
    for key in ("CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT", "CLAUDE_SESSION_ID",
                "ORCA_TERMINAL_ID", "ORCA_PANE_KEY", "ORCA_AGENT_HOOK_PORT", "ORCA_AGENT_HOOK_TOKEN"):
        env.pop(key, None)
    codes = []
    with tempfile.TemporaryDirectory(prefix="matched-research-") as private:
        mcp = Path(private) / "mcp.json"
        mcp.write_text(json.dumps({"mcpServers": {"litellm": research}}))
        mcp.chmod(0o600)
        # Fixed order and cache warmth are limitations, not hidden randomization.
        for name, context in (("before", baseline), ("after", after)):
            codes.append(run_case(name, context, prompt, mcp, env))
    assert source.read_text() == after, "Canonical source moved during comparison"
    print(json.dumps({"finished": True, "exit_codes": codes, "source_unchanged": True}), flush=True)
    return 0 if codes == [0, 0] else 1


if __name__ == "__main__":
    raise SystemExit(main())
