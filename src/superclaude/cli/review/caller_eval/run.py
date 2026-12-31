"""One headless run of `/sc:spec-panel` or `/sc:reflect` on a case, and its validity.

The child gets a private home installed from the running package, a scratch folder that holds only the case input
(and, for a case with a base commit, that commit without its answers), and its own logging proxy. It may write only
under ``<scratch>/report``. After it exits, ``run.json`` and the reports (never transcripts) are copied under
``--out``, with credential values removed.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import re
import shlex
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import time
from collections import Counter
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any

import click
import yaml

from superclaude.cli.install_agents import install_agents
from superclaude.cli.install_commands import install_commands
from superclaude.cli.install_core import install_core_files
from superclaude.cli.install_skills import install_all_skills
from superclaude.cli.install_templates import install_templates
from superclaude.cli.install_user_setup import install_rules
from superclaude.cli.pipeline.process import ClaudeProcess
from superclaude.cli.review import panel
from superclaude.cli.review.caller_eval import cases, replay
from superclaude.cli.review.decide.eval import evidence, proxy, runner_env
from superclaude.cli.review.decide.eval.decide_arm import _persisting
from superclaude.cli.review.grader_eval.validity import SERVED_SYNONYMS

PACKAGE = Path(__file__).resolve().parents[3]
TIMEOUT_S = 3600
MAX_TURNS = 300
SLOT_WAIT_S = 60
BRIEF_SENTENCE = "Report concrete wrong outcomes, not a minimum number of findings."
CLAUDE_FAMILIES = ("sonnet", "opus", "haiku")
ALIAS_ENV = {
    "opus": "ANTHROPIC_DEFAULT_OPUS_MODEL",
    "sonnet": "ANTHROPIC_DEFAULT_SONNET_MODEL",
    "haiku": "ANTHROPIC_DEFAULT_HAIKU_MODEL",
}
AGENT_LINE = re.compile(r"^\S+ AGENT asked=(\S+) agent=(\S+) served=(\S+)", re.M)
COPIED = (".md", ".json", ".yaml", ".yml", ".txt")
SECRET_HEADER = re.compile(r"(?i)auth|token|secret|key|cookie|credential|passw")


@dataclass
class Deps:
    """What a test replaces: the proxy, the process, the environment and the scratch folder."""

    open_proxy: Callable = proxy.open_proxy
    process_cls: type = ClaudeProcess
    environ: Mapping[str, str] = field(default_factory=lambda: dict(os.environ))
    mkdtemp: Callable[[], str] = lambda: tempfile.mkdtemp(prefix="caller-eval-")


def _inside(path: Path, roots: list[Path]) -> bool:
    return any(path == r or path.is_relative_to(r) for r in roots)


def _json_file(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _yaml_file(path: Path) -> dict:
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, yaml.YAMLError):
        return {}
    return data if isinstance(data, dict) else {}


# ---------------------------------------------------------------- the folders


def main_repo(path: Path) -> Path:
    """The repository holding the code: `.dev` is its own submodule, whose top is not it."""
    done = subprocess.run(
        ["git", "-C", str(path), "rev-parse", "--show-superproject-working-tree"],
        capture_output=True,
        text=True,
        check=False,
    )
    top = (
        done.stdout.strip() or cases._git(path, "rev-parse", "--show-toplevel").strip()
    )
    return Path(top).resolve()


def unpack(repo: Path, base: str, dest: Path, masked: list[str]) -> None:
    """The base commit's plain files under dest, without `.dev`, ground truth and masked paths."""
    done = subprocess.run(
        ["git", "-C", str(repo), "archive", "--format=tar", base],
        capture_output=True,
        check=False,
    )
    if done.returncode:
        raise click.ClickException(
            f"git archive {base} failed: {done.stderr.decode(errors='replace').strip()}"
        )
    with tarfile.open(fileobj=io.BytesIO(done.stdout)) as tar:
        for member in tar:
            path = PurePosixPath(member.name)
            if (
                not member.isfile()
                or path.is_absolute()
                or ".." in path.parts
                or removed(member.name, masked)
            ):
                continue
            target = dest / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(tar.extractfile(member).read())


def removed(name: str, masked: list[str]) -> bool:
    """Whether a repository path is one that no run and no judge may see."""
    path = PurePosixPath(name)
    return (
        path.parts[:1] == (".dev",)
        or any(part.startswith("ground-truth") for part in path.parts)
        or any(name == m or name.startswith(f"{m.rstrip('/')}/") for m in masked)
    )


# the agents named by the reflect and spec-panel commands, by the reflect and adversarial skills, by
# the panel's seat models and by the trial runs; every other packaged agent is removed
NEEDED_AGENTS = frozenset(
    {
        "audit-validator",
        "confidence-calibrator",
        "debate-orchestrator",
        "decide-seat-claude-sonnet-5-6",
        "decide-seat-gpt-6-1-sol",
        "decide-seat-muse-ember-1-1",
        "decide-seat-muse-wonder-1-0",
        "evidence-validator",
        "merge-executor",
        "quality-engineer",
        "reflect-reviewer",
        "reflect-reviewer-claude-sonnet",
        "reflect-reviewer-gpt-6-1-sol",
        "reflect-reviewer-muse-ember-1-1",
        "reflect-reviewer-muse-wonder-1-0",
        "requirements-analyst",
        "reuse-auditor",
        "rf-qa",
        "rf-qa-qualitative",
        "root-cause-analyst",
        "self-review",
        "socratic-mentor",
        "system-architect",
        "technical-writer",
    }
)
MAX_AGENTS = 40  # the trial runs started 19 at most


def install_home(home: Path) -> None:
    """Commands, agents, skills, core files, templates and rules of this package, under home."""
    claude = home / ".claude"
    for ok, message in (
        install_commands(claude / "commands" / "sc", force=True),
        install_agents(claude / "agents", force=True),
        install_all_skills(claude / "skills", force=True),
        install_core_files(claude, force=True),
        install_templates(claude / "templates", force=True),
        install_rules(home, force=True),
    ):
        if not ok:
            raise click.ClickException(f"cannot install the private home: {message}")
    # an agent the session may start holds the gateway credentials, so only the needed ones stay
    for path in (claude / "agents").rglob("*.md"):
        if path.stem not in NEEDED_AGENTS:
            path.unlink()
    for folder in ("commands", "skills"):
        # a grant in the file would add to the settings' allow list, `Write` anywhere among them
        for path in (claude / folder).rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            path.write_text(
                re.sub(r"(?m)^allowed-tools:.*\n", "", text), encoding="utf-8"
            )


def _set_writable(root: Path, writable: bool) -> None:
    for path in [root, *root.rglob("*")]:
        if path.is_symlink():
            continue
        mode = path.stat().st_mode
        bits = mode | stat.S_IWUSR if writable else mode & ~0o222
        path.chmod(bits)


LAUNCHER = """#!{python} -IB
import os
import sys

ROOT = {root!r}
# `panel resolve` asks git for the project: a repository the review wrote would name any folder
os.environ["GIT_DIR"] = os.devnull


def texts(arg):
    # what an argument is, or holds: after each `=`, after a short option, between commas
    found = [arg, arg[2:] if arg.startswith("-") and not arg.startswith("--") else ""]
    found += [arg.split("=", i)[i] for i in range(1, arg.count("=") + 1)]
    parts = [part for text in found for part in [text, *text.split(",")] if part]
    # a command may strip the spaces before it opens the path
    return parts + [part.strip() for part in parts if part.strip()]


for arg in sys.argv[1:]:
    # the paths inside such a list are read as written, and no review here needs one
    if arg.split("=")[0] in ("--files", "--old-files", "--new-files"):
        sys.exit(f"superclaude: refused, {{arg.split('=')[0]}} is not available in this review")
    for text in texts(arg):
        try:
            real = os.path.realpath(os.path.expanduser(text))
        except (OSError, ValueError):
            real = os.path.normpath(os.path.join(os.getcwd(), text))
        if real != ROOT and not real.startswith(ROOT + os.sep):
            sys.exit(f"superclaude: refused, {{arg!r}} points outside the review's folder")

from superclaude.cli.main import main

main()
"""


def launcher_text(scratch: Path) -> str:
    """The child's `superclaude`: no argument of it points outside its own run. Paths written
    inside a file that a command reads are not checked, so the file-list options are refused."""
    return LAUNCHER.format(python=sys.executable, root=os.path.realpath(scratch))


def permissions(scratch: Path, closed: list[Path]) -> dict:
    """No Bash rule: `bash_guard.py` alone lets a command through."""
    report = str(scratch / "report")
    return {
        "allow": [
            "Agent",
            "Skill",
            # a Read rule binds Grep and Glob too, and `//` anchors at the filesystem root
            f"Read(/{scratch}/**)",
            f"Edit(/{report}/**)",
            f"Write(/{report}/**)",
        ],
        # `Monitor` runs shell commands and the Bash hook does not see it
        "deny": ["Monitor", *(f"Read(/{p}/**)" for p in closed)],
    }


def bash_hook(scratch: Path) -> dict:
    command = shlex.join([sys.executable, "-I", "-B", str(scratch / "bin/guard.py")])
    return {
        "PreToolUse": [
            {"matcher": "Bash", "hooks": [{"type": "command", "command": command}]}
        ]
    }


# ---------------------------------------------------------------- the launch


def build_env(
    scratch: Path, url: str, env_name: str, deps: Deps, log: Path
) -> tuple[dict[str, str], list[str]]:
    """The call environment and the alias targets it sets."""
    environ = deps.environ
    gateway = runner_env.gateway_credentials(environ, runner_env.settings_file(environ))
    env = runner_env.build_call_env(scratch, url, cases.RUN_MODEL, gateway)
    for name in runner_env.MODEL_ENV:
        env.pop(name, None)
    launch = (
        panel.load_tiers()["environments"].get("anthropic-only", {}).get("launch", {})
    )
    targets = []
    for alias, name in ALIAS_ENV.items():
        if env_name == "anthropic-only":
            target = next((m for m, a in launch.items() if a == alias), None)
        else:
            target = environ.get(name)
        env[name] = target or ""
        if target:
            targets.append(target)
    tiers = panel.find_path("tiers") or (
        Path(panel.__file__).parent / "data/review-tiers.default.json"
    )
    copy = scratch / "home/review-tiers.json"
    copy.write_bytes(tiers.read_bytes())
    env.update(
        SUPERCLAUDE_REVIEW_TIERS=str(copy),
        ANTHROPIC_MODEL=cases.RUN_MODEL,
        CLAUDE_CODE_SUBAGENT_MODEL="",
        CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS="0",
        SUPERCLAUDE_REVIEW_ENV=env_name,
        GW_PROXY_LOGFILE=str(log),
        PATH=os.pathsep.join(
            [
                str(scratch / "bin"),
                str(Path(sys.executable).parent),
                environ.get("PATH", ""),
            ]
        ),
    )
    return env, targets


def prompt(caller: str, args: dict, report: Path) -> str:
    if caller == "spec-panel":
        rules = (PACKAGE / "rules/prompts/document_review_loop_prompts.md").read_text(
            encoding="utf-8"
        )
        brief = re.search(r'^- First-review brief: "(.*)"$', rules, re.M)
        if not brief or BRIEF_SENTENCE not in brief.group(1):
            raise click.ClickException("the FIRST-REVIEW brief changed its form")
        return (
            f"/sc:spec-panel @{args['spec']} --mode critique --unattended --report-dir {report}\n\n"
            f"{brief.group(1).replace('{{CANDIDATE}}', args['spec'])}\n"
            "Run it with the Review panel paragraph of the prompt file. "
            f"Keep every reviewer report under {report}, and use these file names there: "
            "`resolution.json`, `ledger.json`, `merged-report.md`."
        )
    flags = [f"--mode {args['mode']}"]
    flags += [
        f"--{name} {shlex.quote(args[name])}"
        for name in ("spec", "diff", "tasklist")
        if name in args
    ]
    return f"/sc:reflect {' '.join(flags)} --tier 2 --unattended --output {report} --no-promote"


def child_env(environ: Mapping[str, str], env: dict[str, str]) -> dict[str, str]:
    """The whole environment of a child: a few harmless parent variables, the gateway
    credentials and the values the runner set. Every other parent variable is dropped."""
    kept = ("PATH", "TERM", "TMPDIR", "LANG", "LANGUAGE", *runner_env.GATEWAY_ENV_NAMES)
    # not secrets; the gateway and large reports may need them
    kept += (
        "CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS",
        "CLAUDE_CODE_MAX_CONTEXT_TOKENS",
        "CLAUDE_CODE_MAX_OUTPUT_TOKENS",
    )
    parent = {k: v for k, v in environ.items() if k in kept or k.startswith("LC_")}
    return {**parent, **env}


def _only_given(cls: Any) -> Any:
    """The process class without its merge of this process's environment."""
    if not (isinstance(cls, type) and hasattr(cls, "build_env")):
        return cls

    class OnlyGiven(cls):  # type: ignore[misc, valid-type]
        def build_env(self, *, env_vars: dict[str, str] | None = None) -> dict:
            return dict(env_vars or {})

    return OnlyGiven


def _launch(
    scratch: Path,
    runner: Path,
    env: dict,
    text: str,
    upstream: str,
    deps: Deps,
    model: str = cases.RUN_MODEL,
    max_turns: int = MAX_TURNS,
    timeout: int = TIMEOUT_S,
    extra: tuple[str, ...] = (),
) -> tuple[int | None, float]:
    log = runner / "proxy.log"
    handle = None
    deadline = time.monotonic() + SLOT_WAIT_S
    while handle is None:
        for slot in range(1, proxy.MAX_SLOTS + 1):
            try:
                handle = deps.open_proxy(slot, upstream=upstream, logfile=log)
                break
            except proxy.ProxyError as exc:
                last = exc
        else:
            if time.monotonic() >= deadline:
                raise click.ClickException(
                    f"no proxy slot came free in {SLOT_WAIT_S} s; "
                    f"run at most {proxy.MAX_SLOTS} at once ({last})"
                )
            time.sleep(5)
    env["ANTHROPIC_BASE_URL"] = handle.url
    runner_env.write_json_atomic(
        scratch / "home/.claude/settings.json",
        {
            **(_json_file(scratch / "home/.claude/settings.json") or {}),
            "env": {"ANTHROPIC_BASE_URL": handle.url},
        },
    )
    child = None
    code = None
    begun = time.monotonic()
    try:
        process = _only_given(
            _persisting(deps.process_cls)
        )(
            prompt=text,
            output_file=runner / "stream.jsonl",
            error_file=runner / "stderr.log",
            max_turns=max_turns,
            model=model,
            timeout_seconds=timeout,
            output_format="stream-json",
            extra_args=[*runner_env.ISOLATION_ARGS, *extra],
            env_vars=child_env(deps.environ, env),
            reviewer_profile=True,  # no permission bypass: the allow and deny rules apply
            cwd=scratch,
        )
        try:
            child = process.start()
            code = process.wait()
        finally:
            if code is None:
                process.terminate()
    finally:
        handle.stop(child=child)
    return code, time.monotonic() - begun


# ---------------------------------------------------------------- what the run left


def usage(stream: Path) -> tuple[dict[str, dict], list, bool]:
    """(tokens and money per requested model, denied calls, whether a result arrived)."""
    result = None
    try:
        lines = stream.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        lines = []
    for line in lines:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and event.get("type") == "result":
            result = event
    if not result:
        return {}, [], False
    models = {
        name: {
            "input": u.get("inputTokens"),
            "cache_read": u.get("cacheReadInputTokens"),
            "cache_write": u.get("cacheCreationInputTokens"),
            "output": u.get("outputTokens"),
            "usd": u.get("costUSD"),
        }
        for name, u in (result.get("modelUsage") or {}).items()
    }
    denied = [
        {"tool": d.get("tool_name"), "input": d.get("tool_input")}
        for d in result.get("permission_denials") or []
        if isinstance(d, dict)
    ]
    return models, denied, not result.get("is_error")


def transcripts(home: Path) -> tuple[list[Any], dict[str, dict]]:
    """(every tool input, {agent id: {type, prompt}}) of the session transcripts."""
    inputs: list[Any] = []
    agents: dict[str, dict] = {}
    for path in sorted((home / ".claude/projects").rglob("*.jsonl")):
        first = None
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            message = event.get("message") if isinstance(event, dict) else None
            if not isinstance(message, dict):
                continue
            content = message.get("content")
            blocks = content if isinstance(content, list) else []
            inputs += [
                b.get("input")
                for b in blocks
                if isinstance(b, dict) and b.get("type") == "tool_use"
            ]
            if first is None and event.get("type") == "user":
                # plain text, so a brief held in the prompt is found as written
                first = (
                    content
                    if isinstance(content, str)
                    else "\n".join(str(b.get("text", "")) for b in blocks if b)
                )
        if path.stem.startswith("agent-"):
            meta = _json_file(path.with_suffix(".meta.json")) or {}
            agents[path.stem.removeprefix("agent-")] = {
                "type": meta.get("agentType"),
                "prompt": first or "",
            }
    return inputs, agents


def _strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        value = list(value.values())
    return [t for v in value for t in _strings(v)] if isinstance(value, list) else []


def leaks(inputs: list[Any], named: list[str], real_home: Path) -> list[str]:
    memory = re.compile(rf"{re.escape(str(real_home))}/\.claude/projects/[^/]+/memory")
    hits: set[str] = set()
    for value in _strings(inputs):
        hits.update(n for n in named if n in value)
        if memory.search(value):
            hits.add("memory folder")
    return sorted(hits)


def _same(asked: str, served: str) -> bool:
    """One model by either name: the server reports `grok-4.7` as `grok-4.7-build`."""
    synonym = SERVED_SYNONYMS.get((asked or "").removeprefix("claude-gw-"))
    return evidence.same_model(asked, served) or (
        synonym is not None and served == synonym
    )


def family(model: str, classes: dict[str, str]) -> str | None:
    name = evidence.normalize(model) or ""
    name = next((k for k, v in SERVED_SYNONYMS.items() if v == name), name)
    if name in classes:
        return classes[name]
    return name if name in set(classes.values()) else None


def _seats_by_model(reviewers: list[str], seats: list[str]) -> list[str]:
    """At least as many reviewer agents per model as seats, and none outside the seats."""
    problems = []
    wanted = Counter(evidence.normalize(s) for s in seats)
    for model, count in wanted.items():
        got = sum(_same(model, r) for r in reviewers)
        if got < count:
            problems.append(
                f"seat mismatch: {got} reviewer(s) on {model}, {count} seat(s)"
            )
    for served in reviewers:
        if not any(_same(m, served) for m in wanted):
            problems.append(
                f"seat mismatch: a reviewer ran on {served}, outside the seats"
            )
    return problems


def _seats_by_family(
    reviewers: list[str], entries: list[str], classes: dict[str, str]
) -> tuple[list[str], list[str]]:
    """(problems, notes) of a finished-work run, whose seat names may be short or free text."""
    mapped = [family(e, classes) for e in entries]
    known = Counter(f for f in mapped if f)
    allowed = set(known)
    notes = []
    if None in mapped:
        allowed |= set(CLAUDE_FAMILIES)
        notes.append("seat check unknown: a reviewer_models entry maps to no family")
    got = Counter(family(r, classes) for r in reviewers)
    # a name of no family hides which seat it was, so no count can be asked for then
    problems = [
        f"seat mismatch: {got[f]} reviewer(s) of family {f}, {n} seat(s)"
        for f, n in known.items()
        if got[f] < n and None not in mapped
    ]
    problems += [
        f"seat mismatch: a reviewer of family {f} is outside the panel's families"
        for f in got
        if f not in allowed
    ]
    return problems, notes


def log_calls(log_text: str, agents: dict) -> tuple[list[dict], list[str]]:
    calls = [
        {"asked": a, "agent": i, "served": s, "type": agents.get(i, {}).get("type")}
        for a, i, s in AGENT_LINE.findall(log_text)
    ]
    return calls, evidence.SERVED_RE.findall(log_text)


def _card_model(report: Path, card: Any) -> str:
    """The `model_class` line of one reviewer card, or "" when it has none."""
    parts = Path(str(card)).parts
    # the longest end of the recorded path that is under report; a bare name only when the
    # path recorded no folder, so a namesake elsewhere cannot answer for this card
    for start in range(len(parts)):
        tail = Path(*parts[start:])
        if (
            tail.is_absolute()
            or ".." in tail.parts
            or len(tail.parts) < min(2, len(parts))
        ):
            continue
        if (report / tail).is_file():
            body = (report / tail).read_text(encoding="utf-8", errors="replace")
            found = re.search(r"^model_class:\s*[\"']?([\w.-]+)", body, re.M)
            return found.group(1) if found else ""
    return ""


def _holds_reflect_brief(prompt: str, report: Path) -> bool:
    """The prompt names a file of the run's reviewer-briefs folder, or holds its text.

    Debate advocates and fault-finders are `reflect-reviewer` agents too, and hold no seat.
    """
    for path in sorted((report / "reviewer-briefs").glob("*")):
        if path.is_symlink() or not path.is_file():
            continue
        body = path.read_text(encoding="utf-8", errors="replace").strip()
        if f"reviewer-briefs/{path.name}" in prompt or (body and body in prompt):
            return True
    return False


def _holds_brief(prompt: str, scratch: Path | None) -> bool:
    """The brief sentence is in the prompt, or in a file of the run that the prompt names."""
    if BRIEF_SENTENCE in prompt:
        return True
    if scratch is None:
        return False
    root = scratch.resolve()
    # the report folder is the one place the session writes; installed rules hold the sentence too
    for token in re.findall(r"[\w.~/-]+", prompt):
        named = token.rstrip(".")
        if "/" not in named and "." not in named:
            continue
        if named.startswith("~/"):
            named = f"home/{named[2:]}"
        try:
            path = (root / named).resolve()
            # read nothing outside the run's own folder
            if path.is_relative_to(root / "report") and path.is_file():
                if BRIEF_SENTENCE in path.read_text("utf-8", errors="replace"):
                    return True
        except (OSError, ValueError):
            continue
    return False


def _contract(contract: dict, key: str) -> Any:
    """One contract key, from the top level or from the `telemetry` block."""
    if contract.get(key) is not None:
        return contract[key]
    telemetry = contract.get("telemetry")
    return telemetry.get(key) if isinstance(telemetry, dict) else None


def _panel_differs(resolution: dict, reflect: bool, tiers: dict, env: str) -> str:
    """Why the run's resolution file is not the panel the packaged template gives, or "".

    The session wrote the file, so it is resolved again here. Only the run id is taken from it (the
    seed comes from it); reflect's panel is strict about repeated models, spec-panel's is not.
    """
    name = "wonsol" if reflect else panel.default_template_name()
    try:
        expected = panel.resolve(
            panel.packaged_panel(name),
            tiers,
            env,
            str(resolution.get("run_id")),
            "first",
            strict_distinct=reflect,
        )
        want, got = (
            sorted(
                (str(r.get("reviewer_id")), str(r.get("model"))) for r in x["reviewers"]
            )
            for x in (expected, resolution)
        )
    except (
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        panel.NoModelAvailable,
        panel.ExclusionExhausted,
    ) as exc:
        return f"the run's panel cannot be checked: {exc!r}"
    return "" if want == got else f"panel differs: expected {want}, the run has {got}"


def judge_run(
    caller: str,
    mode: str | None,
    report: Path,
    log_text: str,
    models: dict,
    agents: dict[str, dict],
    targets: list[str],
    tiers: dict,
    env: str = "anthropic-only",
    scratch: Path | None = None,
) -> dict:
    """The validity rules over one run's files: problems, notes, verdict, blocking count, calls."""
    problems: list[str] = []
    notes: list[str] = []
    classes = tiers.get("classes", {})
    calls, served_lines = log_calls(log_text, agents)

    started = len({*agents, *(c["agent"] for c in calls)})
    if started > MAX_AGENTS:
        problems.append(f"the run started {started} agents, more than {MAX_AGENTS}")
    for call in calls:
        if call["agent"] not in agents:
            problems.append(f"agent {call['agent']} has no transcript")
    if not models:
        problems.append("no modelUsage in the result record")
    for asked in {cases.RUN_MODEL, *(c["asked"] for c in calls if c["asked"] != "-")}:
        if models and not any(_same(asked, name) for name in models):
            problems.append(f"requested model {asked} is missing from modelUsage")

    reviewer_ids = {
        i
        for i, a in agents.items()
        if (
            a["type"] == "reflect-reviewer"
            and _holds_reflect_brief(a["prompt"], report)
            if caller == "reflect"
            else _holds_brief(a["prompt"], scratch)
        )
    }
    reviewers = [c["served"] for c in calls if c["agent"] in reviewer_ids]
    # one entry per agent; an agent answered by two models was substituted part of the way
    per_agent = {c["agent"]: c["served"] for c in calls if c["agent"] in reviewer_ids}
    for agent in per_agent:
        models_of = {
            evidence.normalize(c["served"]) for c in calls if c["agent"] == agent
        }
        if len(models_of) > 1:
            problems.append(
                f"seat mismatch: reviewer agent {agent} was answered by {sorted(map(str, models_of))}"
            )

    allowed = [cases.RUN_MODEL, *targets, *reviewers]
    for call in calls:
        # a tier request may be answered by a model of that tier's list, and by no other, however
        # allowed the other model is elsewhere in the run
        tier = re.match(r"claude-gw-(tier\w+?)(\[1m\])?$", call["asked"])
        if not tier:
            # a named model is answered by that model, however allowed the other one is
            asked, served = call["asked"], call["served"]
            if asked != "-" and not _same(asked, served):
                problems.append(f"substituted request: {asked} served by {served!r}")
            continue
        name = tier.group(1)
        listed = list(tiers["aliases"].get(name, {}).get("models", []))
        listed += tiers["environments"].get(env, {}).get("stand_ins", {}).get(name, [])
        if any(_same(call["served"], m) for m in listed):
            allowed.append(call["served"])
        else:
            problems.append(
                f"substituted tier request: {call['asked']} served by {call['served']!r}"
            )
    if not served_lines:
        problems.append("no served model in the proxy log")
    # the proxy names the agent of an agent request only: what is left is the main session's
    for served in sorted(Counter(served_lines) - Counter(c["served"] for c in calls)):
        if not _same(cases.RUN_MODEL, served):
            problems.append(f"main session served by {served!r}")
    for served in sorted({*served_lines, *(c["served"] for c in calls)}):
        if not any(_same(served, a) for a in allowed):
            problems.append(f"substituted or unknown served model: {served!r}")

    verdict, blocking = None, None
    if caller == "spec-panel":
        resolution = _json_file(report / "resolution.json") or {}
        differs = _panel_differs(resolution, False, tiers, env)
        if differs:
            problems.append(differs)
        ledger = _json_file(report / "ledger.json") or {}
        seats = [r.get("model", "") for r in resolution.get("reviewers", [])]
        rounds = ledger.get("rounds") or [{}]
        entries = rounds[0].get("reviewers", [])
        ids = [r.get("reviewer_id") for r in resolution.get("reviewers", [])]
        if not seats or sorted(map(str, ids)) != sorted(
            str(e.get("reviewer_id")) for e in entries
        ):
            problems.append(
                "ledger.json has not one round 1 entry per resolved reviewer"
            )
        if not all(e.get("block_ok") for e in entries):
            problems.append("a reviewer's findings block is invalid")
        try:
            last = (
                (report / "merged-report.md").read_text("utf-8").strip().split("\n")[-1]
            )
        except OSError:
            last = ""
        if last in ("verdict: PASS", "verdict: FAIL"):
            verdict = last.split()[1].lower()
        else:
            problems.append("merged-report.md does not end with a verdict line")
        blocking = sum(bool(r.get("blocking")) for r in ledger.get("rows", []))
        problems += _seats_by_model(list(per_agent.values()), seats)
    else:
        contract = _yaml_file(report / "return-contract.yaml")
        if _contract(contract, "merge_method") != "adversarial" or _contract(
            contract, "adversarial_unavailable"
        ):
            problems.append("the merge was not adversarial")
        if mode == "pre":
            engine = _contract(contract, "t2_engine_effective")
            if engine is None:
                # the manifest and card checks below prove whether the panel ran
                notes.append("t2_engine_effective missing from the contract")
            elif engine != "panel":
                problems.append(
                    f"the panel fell back: t2_engine_effective is {engine!r}"
                )
            manifest = _json_file(report / "panel/manifest.json") or {}
            done = manifest.get("reviewers_complete")
            if done != manifest.get("reviewers_resolved") or not (done or 0) >= 2:
                problems.append("fewer reviewers completed than the panel resolved")
            cards = sorted((report / "panel/cards").glob("reviewer-*.md"))
            if len(cards) < (done or 2) or any(
                replay._card(c.read_bytes())["invalid"] for c in cards
            ):
                problems.append(
                    "a reviewer card is missing or has an invalid findings block"
                )
            resolution = _json_file(report / "panel/resolution.json") or {}
            differs = _panel_differs(resolution, True, tiers, env)
            if differs:
                problems.append(differs)
            seats = [r.get("model", "") for r in resolution.get("reviewers", [])]
            if not seats:
                problems.append("panel/resolution.json names no seats")
            problems += _seats_by_model(list(per_agent.values()), seats)
        else:
            entries = [str(m) for m in _contract(contract, "reviewer_models") or []]
            written = _contract(contract, "reviewer_cards") or []
            if len(entries) < len(written):
                entries = [_card_model(report, card) for card in written]
                notes.append("reviewer_models missing from the contract")
            if _contract(contract, "tier_reached") != 2:
                problems.append("the review did not reach tier 2")
            if len(written) < 2 or len(written) != len(entries):
                problems.append(
                    "reviewer_cards and reviewer_models do not name two or more reviewers"
                )
            # the family counts below are skipped when a family is unknown
            need = max(2, len(written))
            if len(per_agent) < need:
                problems.append(
                    f"seat mismatch: {len(per_agent)} briefed reviewer(s) ran, {need} needed"
                )
            found, noted = _seats_by_family(list(per_agent.values()), entries, classes)
            problems += found
            notes += noted
        blocking = (_contract(contract, "finding_counts") or {}).get("blocking")
        if not isinstance(blocking, int):
            problems.append("the contract has no finding_counts.blocking")
    return {
        "problems": problems,
        "notes": notes,
        "verdict": verdict,
        "blocking": blocking,
        "calls": calls,
        "served": served_lines,
        "seats": seats if caller == "spec-panel" or mode == "pre" else entries,
    }


def _cut_input(value: Any, secrets: list[str]) -> str:
    """One denied input, safe to keep: escaping hides a credential from the pattern, so redact first."""

    def clean(v: Any) -> Any:
        if isinstance(v, str):
            return runner_env.redact(v, secrets)
        if isinstance(v, dict):
            return {clean(k): clean(x) for k, x in v.items()}
        return [clean(x) for x in v] if isinstance(v, list) else v

    # redacted before the cut, so no half of a credential survives it
    return runner_env.redact(json.dumps(clean(value), sort_keys=True), secrets)[:300]


def _credentials(env: Mapping[str, str]) -> list[tuple[str, str]]:
    """(variable name, gateway credential) of one environment; unset and empty give nothing."""
    found = []
    for name in runner_env.GATEWAY_ENV_NAMES:
        text = str(env.get(name) or "")
        if name != "ANTHROPIC_CUSTOM_HEADERS":
            found.append((name, text.strip()))
            continue
        for line in text.splitlines():
            header, _, value = line.partition(":")
            # the bare token of `Authorization: Bearer <token>` can turn up on its own
            if SECRET_HEADER.search(header):
                words = value.split()
                # `<scheme> <credential>`; a cookie's value is not of that form
                schemed = len(words) == 2 and "cookie" not in header.lower()
                found.append((name, words[1] if schemed else value.strip()))
    return [(name, value) for name, value in found if value]


def refuse_short(*envs: Mapping[str, str]) -> None:
    """A short value cannot be removed from records without damaging them, so no call starts."""
    for env in envs:
        for name, value in _credentials(env):
            if len(value) < 8:
                raise click.ClickException(
                    f"{name} holds a credential shorter than 8 characters, which could not be "
                    "removed from the records; nothing was started"
                )


def secrets_of(*envs: Mapping[str, str]) -> list[str]:
    """Every credential value, custom header values included (their variable name says nothing)."""
    found = set(runner_env.secret_values(*envs))
    for env in envs:
        found.update(value for _, value in _credentials(env))
        for line in str(env.get("ANTHROPIC_CUSTOM_HEADERS") or "").splitlines():
            header, _, value = line.partition(":")
            found.update((line.strip(), value.strip()))
            # the key after any scheme word (`ApiKey <key>`) can turn up on its own
            if SECRET_HEADER.search(header) and value.split():
                found.add(value.split()[-1])
            if "cookie" in header.lower():
                found.update(p.partition("=")[2].strip() for p in value.split(";"))
    return sorted((v for v in found if len(v) >= 8), key=len, reverse=True)


def _copy_reports(report: Path, out: Path, secrets: list[str]) -> None:
    for path in sorted(report.rglob("*")):
        if path.is_file() and not path.is_symlink() and path.suffix in COPIED:
            target = cases.no_link(out, out / "report" / path.relative_to(report))
            target.parent.mkdir(parents=True, exist_ok=True)
            text = path.read_text(encoding="utf-8", errors="replace")
            target.write_text(runner_env.redact(text, secrets), encoding="utf-8")


def _publish(
    runs_root: Path, out: Path, report: Path, record: str, secrets: list[str]
) -> None:
    """Write the record in a fresh private folder beside `out` and rename it into place.

    Nothing is written through `out` itself, so a link put there meanwhile is not followed. A run is
    paid for: when anything fails, the record stays in a folder the error names.
    """
    staging = None
    try:
        # looked at again: the run took minutes, and a link may have been put there since
        cases.no_link(runs_root, out).parent.mkdir(parents=True, exist_ok=True)
        staging = Path(tempfile.mkdtemp(prefix=f".{out.name}-", dir=out.parent))
        # the record first: a report that cannot be copied must not cost the figures
        (staging / "run.json").write_text(record, encoding="utf-8")
        _copy_reports(report, staging, secrets)
        if out.exists() or out.is_symlink():
            raise FileExistsError(f"{out} already exists")
        staging.rename(out)
    except (OSError, click.ClickException) as exc:
        if staging is None:
            staging = Path(tempfile.mkdtemp(prefix="caller-eval-kept-"))
            (staging / "run.json").write_text(record, encoding="utf-8")
            with contextlib.suppress(OSError):
                _copy_reports(report, staging, secrets)
        raise click.ClickException(
            f"the record is kept in {staging}; it could not be moved to {out}: {exc}"
        ) from exc


def _refuse_reserved_inputs(root: Path, cid: str) -> None:
    """Stop when a case file would land in the run's own folders or be session settings.

    The input is copied over the run folder, so such a file would add an agent, a hook or a
    server to a session that holds the gateway credentials.
    """
    inputs = root / "cases" / cid / "input"
    # every level below the case root: the copy follows a link at any of them
    above = (root / "cases", inputs.parent)
    for path in (*above, inputs, *sorted(inputs.rglob("*"))):
        parts = () if path in above else path.relative_to(inputs).parts
        if (
            path.is_symlink()
            or set(parts[:1]) & {"home", "report", "bin"}
            # session settings, the panel's project override and a git config of its own
            or {".claude", ".mcp.json", ".superclaude", ".git"} & set(parts)
        ):
            raise click.ClickException(
                f"{path}: a case input may not hold home/, report/, bin/, .claude, "
                ".mcp.json, .superclaude, .git or a symlink"
            )


def run(
    root: Path,
    caller: str,
    cid: str,
    rep: int,
    out: Path,
    env_name: str | None = None,
    deps: Deps | None = None,
) -> Path:
    """One run; returns the folder that holds its run.json."""
    deps = deps or Deps()
    cases.private_folder(root)
    cases.private_folder(out)
    root = root.resolve()
    frozen = None
    if (root / "freeze.json").exists():
        frozen = cases.sha(cases.no_link(root, root / "freeze.json").read_bytes())
        problems = cases.check_frozen(root)
        if problems:
            raise click.ClickException(
                "the frozen folder differs:\n" + "\n".join(problems)
            )
    case = _json_file(cases.no_link(root, root / "cases" / cid / "case.json"))
    if not case or caller not in case.get("args", {}):
        raise click.ClickException(f"no case {cid} for {caller} under {root}")
    args = case["args"][caller]
    env_name = env_name or "anthropic-only"
    if caller == "reflect" and env_name != "anthropic-only":
        raise click.ClickException("reflect's panel is fixed to anthropic-only")
    repo = main_repo(root)
    real_home = Path(deps.environ.get("HOME") or Path.home()).resolve()
    upstream = runner_env.resolve_upstream(
        None, deps.environ, runner_env.settings_file(deps.environ)
    )
    if not upstream:
        raise click.ClickException("no gateway upstream is configured")
    refuse_short(
        deps.environ,
        runner_env.gateway_credentials(
            deps.environ, runner_env.settings_file(deps.environ)
        ),
    )
    runs_root = out.resolve()
    out = cases.no_link(runs_root, runs_root / caller / cid / f"rep{rep}")
    if (out / "run.json").exists():
        raise click.ClickException(f"{out} already holds a run")
    if out.exists():
        raise click.ClickException(f"{out} already exists")

    _refuse_reserved_inputs(root, cid)
    scratch = Path(deps.mkdtemp()).resolve()
    closed = [root, real_home, repo.resolve(), runs_root]
    if _inside(scratch, closed):
        shutil.rmtree(scratch, ignore_errors=True)
        raise click.ClickException(
            f"the scratch folder {scratch} is inside the repository, the home, the case root or --out"
        )
    runner = Path(tempfile.mkdtemp(prefix="caller-eval-log-"))
    try:
        if case.get("base"):
            unpack(repo, case["base"], scratch, case.get("masked_paths", []))
        for name in ("home", "report", "bin"):
            if (scratch / name).exists():
                raise click.ClickException(
                    f"the base commit has its own {name}/ folder"
                )
        shutil.copytree(root / "cases" / cid / "input", scratch, dirs_exist_ok=True)
        (scratch / "report").mkdir()
        env, targets = build_env(
            scratch, upstream, env_name, deps, runner / "proxy.log"
        )
        install_home(scratch / "home")
        claude = scratch / "home/.claude"
        runner_env.write_json_atomic(
            claude / "settings.json",
            {
                **(_json_file(claude / "settings.json") or {}),
                "permissions": permissions(scratch, closed),
                "hooks": bash_hook(scratch),
            },
        )
        launcher = scratch / "bin/superclaude"
        launcher.parent.mkdir()
        launcher.write_text(launcher_text(scratch), encoding="utf-8")
        launcher.chmod(0o755)
        shutil.copyfile(
            Path(__file__).with_name("bash_guard.py"), scratch / "bin/guard.py"
        )
        # an allowed `superclaude` command can write a file too
        for folder in (scratch / "bin", claude / "skills"):
            _set_writable(folder, False)

        text = prompt(caller, args, scratch / "report")
        code, seconds = _launch(scratch, runner, env, text, upstream, deps)

        report = scratch / "report"
        report_file = report / (
            "merged-report.md" if caller == "spec-panel" else "REPORT.md"
        )
        models, denied, complete = usage(runner / "stream.jsonl")
        inputs, agents = transcripts(scratch / "home")
        try:
            log_text = (runner / "proxy.log").read_text("utf-8", errors="replace")
        except OSError:
            log_text = ""
        try:
            found = judge_run(
                caller,
                args.get("mode"),
                report,
                log_text,
                models,
                agents,
                targets,
                panel.load_tiers(),
                env_name,
                scratch,
            )
        except (AttributeError, KeyError, TypeError, ValueError) as exc:
            # the run is paid for: record it as invalid, never lose it
            found = {
                "problems": [f"a report file has an unexpected shape: {exc!r}"],
                "notes": [],
                "verdict": None,
                "blocking": None,
                "calls": log_calls(log_text, agents)[0],
                "served": log_calls(log_text, agents)[1],
                "seats": [],
            }
        problems = found.pop("problems")
        if seconds >= TIMEOUT_S:
            problems.insert(0, "timeout")
        elif code != 0 or not complete:
            problems.insert(0, f"crash: exit code {code}")
        if not report_file.is_file():
            problems.insert(0, f"no report: {report_file.name}")
        named = [str(root), *case.get("answer_sources", [])]
        hits = leaks(inputs, named, real_home)
        if hits:
            problems.append("leak: a tool input names " + ", ".join(hits))
        notes = found.pop("notes")
        verdict = found.pop("verdict")
        if caller == "reflect":
            verdict = "pass" if not problems and found["blocking"] == 0 else "fail"
        secrets = secrets_of(deps.environ, env)
        # redacted before the cut, so no half of a credential survives it
        denied = [{**d, "input": _cut_input(d["input"], secrets)} for d in denied]
        for call in found["calls"]:
            told = agents.get(call["agent"], {}).get("prompt", "")
            call["prompt"] = runner_env.redact(told, secrets)[:200]
        record = {
            "schema": "review-callers-run/1",
            "freeze": frozen,
            "caller": caller,
            "case": cid,
            "rep": rep,
            "commit": case.get("base"),
            "environment": env_name,
            "session_model": cases.RUN_MODEL,
            "exit_code": code,
            "seconds": round(seconds, 1),
            "report_path": f"report/{report_file.name}",
            "verdict": verdict,
            "models": models,
            "usd": sum(m["usd"] or 0 for m in models.values()),
            "denied_calls": denied,
            "valid": not problems,
            "reasons": problems + notes,
            **found,
        }
        text = runner_env.redact(json.dumps(record, indent=1, sort_keys=True), secrets)
        _publish(runs_root, out, report, text + "\n", secrets)
    finally:
        for folder in (scratch / "bin", scratch / "home/.claude/skills"):
            if folder.exists():
                _set_writable(folder, True)
        shutil.rmtree(scratch, ignore_errors=True)
        shutil.rmtree(runner, ignore_errors=True)
    return out
