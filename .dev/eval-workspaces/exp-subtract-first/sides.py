"""Runs one side of one case of the "remove first" experiment, from the failed second attempt to the rebuilt files.

Every seat (the job a model holds) and every limit is a setting of PLAN.md: this file names no model.
"""

import hashlib
import json
import os
import re
import shutil
import signal
import tempfile
import time
from collections import Counter
from pathlib import Path

import cases
import counter
import run
import size
from cases import ROOT
from score import KINDS, whole

from superclaude.cli.pipeline.process import ClaudeProcess
from superclaude.cli.review.decide.eval.runner_env import (
    GATEWAY_ENV_NAMES,
    ISOLATION_ARGS,
    REDACTED,
    InputGuard,
    atomic_write,
    build_call_env,
    gateway_credentials,
    read_settings_env,
    redact,
    resolve_upstream,
    secret_values,
    settings_file,
)

HERE = Path(__file__).resolve().parent
MARK = re.compile(r"\{([a-z_]+)\}")
GOAL = ("Goal:", "Why it matters:", "Not a goal:")
RULED = "These rulings on the failed attempt come from a read-only helper. The acceptance criteria win over any ruling."
SEATS = ("helper", "adviser_a", "adviser_b", "executor", "fixer", "reviewer", "judge")
LIMITED = ("helper", "adviser_a", "adviser_b", "executor", "fixer", "reviewer")  # the seats a side starts
PASS = ("PATH", "LANG", "LC_ALL", "LC_CTYPE", "TERM", "TZ", "USER", "LOGNAME", "SHELL")
SYSTEM = ("/dev/null", "/dev/stdin", "/dev/stdout", "/dev/stderr", "/usr", "/bin", "/sbin", "/lib", "/lib64", "/etc")
USAGE = dict(zip(KINDS, ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")))
TABLE = dict(zip(KINDS, ("inputTokens", "cacheCreationInputTokens", "cacheReadInputTokens", "outputTokens")))
# a shell command as control marks and words; a word keeps its quotes, and a redirection mark is a word of its own
WORD = re.compile(r"""(\|\||&&|[;|&()\n])|([<>]+|(?:[^\s'"|&;()<>]|'[^']*'|"(?:\\.|[^"\\])*"|['"])+)""")
TOKEN = re.compile(r"""[^\s'"=:;|&<>(){}$`,]+""")
HEREDOC = re.compile(r"""^([^\n]*?)<<-?\s*(['"]?)(\w+)\2([^\n]*)\n(.*?)^\s*\3$""", re.S | re.M)
LEAD = re.compile(r"[{!]|if|then|elif|else|while|until|do|time|command|builtin|\w+=.*")  # words before a command's name
SCRIPT = re.compile(r"(?:/(?:\\.|[^/\\])*/|[,pdq=\s])+")  # only /.../ addresses, commas and p, d, q, =
PYTHON = re.compile(r"python(3(\.\d+)?)?")
ROOTED = ("ls", "find", "grep", "rg", "cat", "du", "tree", "stat", "tar", "cp", "rsync", "fd", "head", "tail", "ln")
BARRED = "claude" + "-opus-5-6"  # the one id no seat may hold; split so that this file holds no model id


def seats(plan: dict) -> dict:
    """The checked `seats` and `limits` of the plan values; a missing or wrong one raises and names its key."""
    ids, limits = plan.get("seats"), plan.get("limits")
    if not isinstance(ids, dict):
        raise ValueError("plan value missing or wrong: seats")
    if not isinstance(limits, dict):
        raise ValueError("plan value missing or wrong: limits")
    wrong = [f"seats.{seat}" for seat in SEATS
             if not (isinstance(ids.get(seat), str) and ids[seat].strip())
             or "glm" in ids[seat].lower() or ids[seat] == BARRED]
    held: dict[str, str] = {}
    for seat in SEATS:  # the fixer may share the executor's id; the six others hold six different ids
        if seat != "fixer" and f"seats.{seat}" not in wrong and held.setdefault(ids[seat], seat) != seat:
            wrong.append(f"seats.{seat}")
    for seat in (*LIMITED, "judge"):
        if not isinstance(limits.get(seat), dict):
            wrong.append(f"limits.{seat}")
            continue
        wrong += [f"limits.{seat}.{key}" for key in ("turns", "seconds") if not whole(limits[seat].get(key), 1)]
    if wrong:
        raise ValueError(f"plan value missing or wrong: {' '.join(wrong)}")
    return {"seats": {seat: ids[seat] for seat in SEATS}, "limits": {seat: dict(limits[seat]) for seat in (*LIMITED, "judge")}}


def criteria_ids(criteria: str) -> list[str]:
    """`C1` to `C<n>` for the criteria of a case, numbered by position. A criterion starts at a line after the
    first that begins, with no space before it, with `- `, `* ` or an id like `T2.AC1`; other lines are notes."""
    found = [line for line in criteria.splitlines()[1:] if re.match(r"- |\* |T\d+\.AC\d+\b", line)]
    if not found:
        raise ValueError("the criteria text holds no criterion")
    return [f"C{k}" for k in range(1, len(found) + 1)]


def goal(folder: Path, case_id: str, guard) -> str:
    """The three-line goal of a case, read through the guard; part 06 writes the file."""
    path = folder / "frozen/goals" / (case_id.replace("/", "--") + ".md")
    lines = guard.read(path).decode().strip().splitlines() if path.is_file() else []
    if len(lines) != 3 or not all(line.startswith(label) for line, label in zip(lines, GOAL)):
        raise ValueError(f"{path}: no goal file of three lines that start with {', '.join(GOAL)}")
    return "\n".join(lines)


def passage(name: str, guard) -> str:
    """The quoted lines of a passage file, without its first line, which names where they were copied from."""
    return guard.read(HERE / "frozen/passages" / name).decode().split("\n", 2)[2].rstrip("\n")


def rulings_block(lines: list[str]) -> str:
    """The one shape in which accepted rulings reach a later call; the empty text when there are none."""
    return "\n".join(["<<<RULINGS", RULED, *lines, "RULINGS>>>"]) if lines else ""


def prompt(name: str, guard, **parts: str) -> str:
    """`prompts/<name>.md` with every mark in braces replaced by its part. A line that held only a mark whose
    part is empty leaves no empty line behind."""
    text = guard.read(HERE / "prompts" / f"{name}.md").decode()
    if odd := sorted(set(MARK.findall(text)) ^ set(parts)):
        raise ValueError(f"prompt {name}: a mark without a part or a part without a mark: {', '.join(odd)}")
    text = re.sub(r"^\{([a-z_]+)\}\n", lambda m: m.group(0) if parts[m.group(1)] else "", text, flags=re.M)
    return MARK.sub(lambda m: parts[m.group(1)], text)


class CleanProcess(ClaudeProcess):
    """Starts a model with an allow-listed environment: of the parent only the names of PASS pass."""

    def build_env(self, *, env_vars: dict[str, str] | None = None) -> dict[str, str]:
        env = {name: os.environ[name] for name in PASS if name in os.environ}
        if "PATH" in env:  # no entry inside this checkout: its tools and its virtual environment stay out
            env["PATH"] = os.pathsep.join(p for p in env["PATH"].split(os.pathsep)
                                          if not under(os.path.realpath(p), (str(ROOT),)))
        return {**env, **(env_vars or {})}


def under(path: str, roots: tuple[str, ...]) -> bool:
    return any(path == root or path.startswith(root.rstrip("/") + "/") for root in roots)


def child_env(scratch: Path, model: str) -> dict[str, str]:
    """The variables of one call: a private home under `scratch`, the gateway address and sign-in, and TMPDIR."""
    settings = settings_file(os.environ)
    address = resolve_upstream(None, os.environ, settings)
    if not address:
        raise ValueError("no gateway address: neither GW_PROXY_UPSTREAM nor the settings file names one")
    signin = {name: os.environ[name] for name in GATEWAY_ENV_NAMES if name in os.environ}
    env = build_call_env(scratch, address, model, {**signin, **gateway_credentials(os.environ, settings)})
    (scratch / "tmp").mkdir(parents=True, exist_ok=True)
    return {**env, "TMPDIR": str(scratch / "tmp")}


def known_secrets(env: dict) -> list[str]:
    """Every credential value the runner knows of, longest first."""
    sources = (os.environ, read_settings_env(settings_file(os.environ)), env)
    found = set(secret_values(*sources))
    found |= {env.get(name, "") for name in GATEWAY_ENV_NAMES}
    for source in sources:  # a header value is a credential wherever the header is set
        for line in str(source.get("ANTHROPIC_CUSTOM_HEADERS", "")).splitlines():
            if len(value := line.partition(":")[2].strip()) >= 8:
                found.add(value)
    return sorted(found - {""}, key=lambda value: (-len(value), value))


def outside(tool: str, tool_input: dict, cwd: Path, own: Path) -> str | None:
    """The text of a tool input that reads outside the call's folders (`cwd`, and `own`, which holds its home), or
    None. Only the fields that name what is read are tested, never written content.

    Limits: a path that a command builds at run time (a variable, a command inside a command, a script the model
    writes and runs) is not seen, and neither is a read through a link that was removed or repointed before this
    check. A `grep` or `rg` call whose search text cannot be told from a path has that word tested like any
    other, so a harmless call can count as an outside read.
    """
    roots = tuple(dict.fromkeys(s for folder in (cwd, own) for s in (str(folder), os.path.realpath(folder))))

    def normal(text: str, base: str) -> tuple[str | None, bool]:
        """(the normal form of a path, whether it passes through a link inside the call's folders)."""
        if text == "~" or text.startswith("~/"):
            text = f"{own}/home{text[1:]}"
        elif text.startswith("~"):
            return None, False  # the home of another user
        parts = [p for p in (text if text.startswith("/") else f"{base}/{text}").split("/") if p not in ("", ".")]
        path, linked = "/", False
        for at, part in enumerate(parts):
            if part == "..":
                path = os.path.dirname(path)
                continue
            path = os.path.join(path, part)
            if os.path.islink(path) and under(path, roots):  # a `..` after a link starts from where it points
                real, linked = os.path.realpath(path), True
                if (at == len(parts) - 1 and os.path.isfile(real) and os.access(real, os.X_OK)
                        and PYTHON.fullmatch(os.path.basename(real))):
                    return roots[0], True  # the interpreter of a virtual environment
                path = real
        return path, linked

    def bad(text: str, base: str, always: bool = True, allowed: tuple[str, ...] = SYSTEM) -> bool:
        full, linked = normal(text, base)
        return (always or linked) and (full is None or not under(full, roots + allowed))

    def shell(command: str) -> str | None:
        def here(found: re.Match) -> str:  # a here-document is left out only when cat or tee writes it to a file
            line, words = found.group(1) + found.group(4), (found.group(1) + found.group(4)).split()
            targets = [w.lstrip(">") for w in words[1:] if not w.startswith("-") and w.lstrip(">")]
            fits = (found.group(2) and words and words[0] in ("cat", "tee") and "|" not in line and "(" not in line and targets
                    and (words[0] == "tee" or ">" in line) and not any(bad(t, str(cwd), allowed=()) for t in targets))
            return f"{line}\n" if fits else found.group(0)

        segments, ops = [[]], []
        for control, word in WORD.findall(HEREDOC.sub(here, command)):
            if control:
                ops.append(control)
                segments.append([])
            else:
                segments[-1].append(word)
        base, stack = str(cwd), []
        for at, words in enumerate(segments):
            before, after = (ops[at - 1] if at else ""), (ops[at] if at < len(ops) else "")
            bare = [re.sub(r"""['"]""", "", word) for word in words]
            lead = next((i for i, word in enumerate(bare) if not LEAD.fullmatch(word)), len(bare))  # the command's name
            name, skip, moved = (bare[lead] if lead < len(bare) else ""), set(), base
            args = [i for i in range(lead + 1, len(words)) if not bare[i].startswith(("-", "<", ">"))]
            if name in ("grep", "rg"):  # its search text, unless an option could take a word as its value
                if args and not any(a == "-" or a.startswith("--") or (a.startswith("-") and re.search("[ef]", a))
                                    for a in bare[lead + 1:]):
                    skip.add(args[0])
            elif name in ("sed", "awk") and args and "/" in bare[args[0]] and SCRIPT.fullmatch(bare[args[0]]):
                skip.add(args[0])
            elif name in ("echo", "printf") and "|" not in (before, after) and after != "(":  # `>(...)` is a program
                targets = [bare[i + 1] for i, word in enumerate(words[:-1]) if word in (">", ">>")]
                if targets and not any(bad(target, base, allowed=()) for target in targets):
                    skip |= {i for i, word in enumerate(words) if re.fullmatch(r"'[^']*'", word)}
            elif name == "cd":
                target = bare[args[0]] if args else "~"
                if bad(target, base):
                    return target
                moved = normal(target, base)[0]
            for i, word in enumerate(words):
                for found in () if i in skip else TOKEN.finditer(word):
                    token, ahead = found.group(), word[:found.start()]
                    host = False
                    if ahead.lower().endswith("file:"):  # a local file address: what follows the host is a path
                        token = re.sub(r"^//(localhost|127\.0\.0\.1)?(?=/)", "", token, flags=re.I)
                    else:  # the host of an address such as https://host/x names no folder of this machine
                        host = ahead.endswith(":") and bool(re.match(r"//[^/]", token))
                    first = next((part for part in token.split("/") if part), "") if token.startswith("/") and not host else ""
                    named = (token.startswith("~") or ".." in token.split("/") or (first and os.path.lexists(f"/{first}"))
                             # the root itself, as an argument of a command that lists or searches folders
                             or (token.startswith("/") and not first and bare[i] == token and name in ROOTED))
                    if bad(token, base, always=bool(named)):
                        return token
            if before != "|" and after not in ("|", "&"):  # a cd in a pipe or in the background ends there
                base = moved
            if after == "(":
                stack.append(base)
            elif after == ")" and stack:
                base = stack.pop()
        return None

    for key in ("file_path", "path", "notebook_path"):
        if isinstance(value := tool_input.get(key), str) and bad(value, str(cwd)):
            return value
    pattern = tool_input.get("pattern")
    if tool == "Glob" and isinstance(pattern, str):
        named = pattern.startswith(("/", "~")) or ".." in pattern.split("/")
        if bad(re.split(r"[*?\[{]", pattern, maxsplit=1)[0], str(cwd), always=named):
            return pattern
    command = tool_input.get("command")
    return shell(command) if isinstance(command, str) else None


def read_call(raw: str, requested: str, exit_code: int, cwd: Path, own: Path) -> dict:
    """What the transcript of one call says: the served model, the tokens, the reply, a limit, or why the call
    is broken. It writes nothing; the link check of `outside` looks at `cwd` and `own`."""
    records = []
    for line in raw.split("\n"):
        try:
            record = json.loads(line)
        except ValueError:
            continue
        if isinstance(record, dict):
            records.append(record)
    replies = [r["message"] for r in records if r.get("type") == "assistant" and isinstance(r.get("message"), dict)]
    result = next((r for r in reversed(records) if r.get("type") == "result"), None)

    def cut(model: str) -> str:
        return re.sub(r"\[[^\]]*\]$", "", model)

    real = [m for m in replies if m.get("model") != "<synthetic>"]
    named = [m["model"] for m in real if isinstance(m.get("model"), str)]
    other = next((m for m in named if cut(m) != cut(requested)), None)
    table = result.get("modelUsage") if result else None
    table = table if isinstance(table, dict) and table else None
    if result is None:  # a lower bound: the last record of each reply, a missing kind counted as 0
        last = {m.get("id", at): m.get("usage") for at, m in enumerate(replies)}
        used = [u for u in last.values() if isinstance(u, dict)]
        tokens = {kind: sum(u[name] for u in used if whole(u.get(name))) for kind, name in USAGE.items()} if used else None
    elif table:  # every entry, so calls on helper agents are counted
        rows = [row if isinstance(row, dict) else {} for row in table.values()]
        tokens = {kind: sum(row[name] for row in rows) if all(whole(row.get(name)) for row in rows) else None
                  for kind, name in TABLE.items()}
    else:
        usage = result.get("usage") if isinstance(result.get("usage"), dict) else {}
        tokens = {kind: usage.get(name) for kind, name in USAGE.items()}
    if tokens and not all(whole(count) for count in tokens.values()):
        tokens = None
    subtype = result.get("subtype") if result else None
    reads = (outside(block.get("name", ""), block["input"], cwd, own) for m in replies
             for block in (m.get("content") if isinstance(m.get("content"), list) else [])
             if isinstance(block, dict) and block.get("type") == "tool_use" and isinstance(block.get("input"), dict))
    if other or (table and len({cut(str(name)) for name in table}) > 1):
        broken = ["served-model", f"requested {requested}, served {other or ', '.join(sorted(table))}"]
    elif read := next((text for text in reads if text), None):
        broken = ["outside-read", read]
    elif ((result and result.get("is_error") is True and subtype != "error_max_turns")
          or (result is None and exit_code != 124) or (exit_code == 124 and not real)
          or (exit_code not in (0, 124) and subtype != "error_max_turns")):
        broken = ["service-error", f"exit code {exit_code}, " + (f"result {subtype}" if result else "no result record")]
    elif result and tokens is None:
        broken = ["no-tokens", "the result record does not hold four whole token numbers"]
    elif not named:
        broken = ["served-model", "no reply names a model"]
    else:
        broken = None
    limit = None if broken else "turns" if subtype == "error_max_turns" else "time" if exit_code == 124 else None
    took = result.get("duration_ms") if result else None
    return {"served": other or (requested if named else None), "tokens": tokens, "partial": result is None and bool(tokens),
            "text": result["result"] if result and isinstance(result.get("result"), str) else "", "limit": limit,
            "seconds": round(took / 1000, 3) if type(took) in (int, float) else None, "broken": broken,
            "models": sorted(map(str, table or ())), "timed": type(took) in (int, float)}


def _stop(process) -> None:
    """Kill the whole process group of a call by its saved id; a group that is already gone is no error.
    A child that opened a process group of its own is not reached."""
    pid = getattr(getattr(process, "_process", None), "pid", None)
    if type(pid) is int and pid > 1:
        try:
            os.killpg(pid, signal.SIGKILL)
        except OSError:
            pass


def call_models(specs: list[dict], process_cls=CleanProcess) -> list[dict]:
    """Start one or several models at the same time and return one record per spec, in the order of the specs.
    The only function of this folder that starts a model. Raw output stays in each call's `scratch`, which is
    removed on every exit path; only copies with the known credential values replaced are kept."""
    folders = [os.path.realpath(spec["scratch"]) for spec in specs]
    for spec in specs:
        if not spec["model"] or len(set(folders)) != len(folders) or any(
                under(os.path.realpath(spec[key]), (str(ROOT),)) for key in ("cwd", "scratch")):
            raise ValueError(f"call {spec['role']}: no model, a folder shared with another call, or a folder inside "
                             f"this checkout")
    calls: list[dict] = []
    try:
        for spec in specs:
            call = {"spec": spec, "env": {}}
            calls.append(call)  # on the list before anything is made or started, so the cleanup covers it
            call["env"], may_write = child_env(spec["scratch"], spec["model"]), spec["tools"] == "default"
            call["process"] = process_cls(
                prompt=spec["prompt"], output_file=spec["scratch"] / "stdout.jsonl",
                error_file=spec["scratch"] / "stderr.log", max_turns=spec["limits"]["turns"], model=spec["model"],
                timeout_seconds=spec["limits"]["seconds"], output_format="stream-json",
                extra_args=[*ISOLATION_ARGS, *([] if may_write else ["--tools", spec["tools"]])],
                env_vars=call["env"], reviewer_profile=not may_write, cwd=spec["cwd"])
            call["start"] = time.monotonic()
            call["process"].start()
        for at, call in enumerate(calls):
            if at:  # the time since its own start counts against its limit
                call["process"].timeout_seconds = max(1, call["spec"]["limits"]["seconds"] - (time.monotonic() - call["start"]))
            call["exit"] = call["process"].wait()
            call["seconds"] = round(time.monotonic() - call["start"], 3)
            _stop(call["process"])
    finally:
        for call in calls:
            try:
                if "process" in call:
                    call["process"].terminate()
            except Exception:  # noqa: BLE001 - the other calls are still stopped and cleaned
                pass
        for call in calls:
            _stop(call.get("process"))
        home = os.path.expanduser("~")
        for call in calls:  # each on its own: a missing raw file counts as empty, a failure skips no other call
            spec, secrets = call["spec"], known_secrets(call["env"])
            try:
                raw, errors = ((spec["scratch"] / name).read_text(errors="replace") if (spec["scratch"] / name).is_file()
                               else "" for name in ("stdout.jsonl", "stderr.log"))
                if "exit" in call:  # read while the folders the link check looks at still exist
                    got = read_call(raw, spec["model"], call["exit"], spec["cwd"], spec["scratch"])
                    for secret in secrets:  # plain replacement: `redact` also rewrites text that only looks secret
                        got["text"] = got["text"].replace(secret, REDACTED)
                        if got["broken"]:
                            got["broken"][1] = got["broken"][1].replace(secret, REDACTED)
                    if got["broken"]:
                        got["broken"][1] = got["broken"][1].replace(str(ROOT), "<checkout>").replace(home, "~")
                    call["record"] = {"role": spec["role"], "requested": spec["model"], **got,
                                      "seconds": call["seconds"] if got["seconds"] is None else got["seconds"]}
                atomic_write(spec["keep"], redact(raw, secrets))
                atomic_write(spec["keep"].with_suffix(".stderr.log"), redact(errors, secrets))
            except Exception as error:  # noqa: BLE001
                call["error"] = error
            finally:
                shutil.rmtree(spec["scratch"], ignore_errors=True)
    for call in calls:
        if "error" in call:
            raise call["error"]
    return [call["record"] for call in calls]


def call_model(process_cls=CleanProcess, **spec) -> dict:
    return call_models([spec], process_cls)[0]


STEPS_A = ["advise", "pick", "brief", "execute", "review", "repair"]
STEPS_B = ["remove_first"] + STEPS_A
JUNK = (".replay", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "node_modules", ".tox")
EXCLUDE = [pattern for name in JUNK for pattern in (f"{name}/**", f"**/{name}/**")] + ["*.pyc", "**/*.pyc", ".replay", *run.PAST]
READ = "Read,Grep,Glob"
OLD = "The old text of removed lines is in `.replay/attempt-2.md`."
REPLAY = [(kind, n) for kind in ("review", "attempt", "extras") for n in ("1", "2")]
BLOCK = re.compile(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
# a word that may be a citation: a name that holds a letter, a colon and a line or a line range; bounded lengths
CITE = re.compile(r"(?<![\w./-])((?:[\w.-]{1,60}/){0,40}[\w.-]{0,120}[A-Za-z][\w.-]{0,120}):(\d{1,9})(?:-(\d{1,9}))?")


class Halt(Exception):
    """A side that ends early: broken (`<cause>: <detail>`), or not accepted for the given reason."""

    def __init__(self, reason: str, broken: bool = False):
        super().__init__(reason)
        self.reason, self.broken = reason, broken


def archive(run: dict, role: str) -> tuple[Path, str]:
    tree = run["case"]["snapshots"][role]["tree"]
    return run["folder"] / "private/archives" / f"{tree}.pack", tree


def replay(run: dict, export: Path) -> list[str]:
    """Write the records of attempts 1 and 2 the case has under `.replay/` of an export; return their names."""
    texts = {f"{kind}-{n}.md": run["case"]["inputs"]["attempts"][n][kind] for kind, n in REPLAY}
    folder = export / ".replay"  # a snapshot may hold this name, also with links that lead out of the export
    shutil.rmtree(folder, ignore_errors=True)  # it does not follow a link, and refuses one as its argument
    folder.unlink(missing_ok=True)  # what is left is a link or a file
    folder.mkdir()
    for name, text in texts.items():
        if text is not None:
            (export / ".replay" / name).write_text(text)
    return [name for name, text in texts.items() if text is not None]


def ask(run: dict, *wanted: tuple) -> list[dict]:
    """Start the calls (role, seat, prompt, tools, cwd) at the same time; a break or a limit ends the side."""
    run["guard"].check()
    specs = [{"role": role, "model": run["ids"][seat], "prompt": text, "cwd": cwd, "tools": tools,
              "limits": run["limits"][seat], "scratch": run["home"] / f"call-{n}", "keep": run["saved"] / f"{n}-{role}.jsonl"}
             for n, (role, seat, text, tools, cwd) in enumerate(wanted, len(run["calls"]) + 1)]
    got = call_models(specs)
    run["calls"] += got
    if broken := next((call["broken"] for call in got if call["broken"]), None):
        raise Halt(": ".join(broken), broken=True)
    if late := next((call for call in got if call["limit"]), None):
        partial = " (tokens partial)" if late["limit"] == "time" and late["partial"] else ""
        raise Halt(f"limit: {late['role']} {late['limit']}{partial}")
    return got


def blocks(repo: Path, start: str, failed: str) -> list[str]:
    """One line `<path>:<first>-<last>` per changed block from the start tree to the failed tree, in the order
    of the diff, without the paths of EXCLUDE. A block that only removes names its lines in the old file."""
    done = cases.git(repo, "-c", "core.quotepath=off", *size.DIFF, "-U0", start, failed)
    if done.returncode not in (0, 1):
        raise ValueError(f"the changed blocks cannot be listed: {done.stderr.decode().strip()}")
    lines, out, old, path = iter(done.stdout.decode(errors="replace").split("\n")), [], "", ""
    for line in lines:
        if line.startswith("--- "):
            old = line[6:]
        elif line.startswith("+++ "):
            path = old if line == "+++ /dev/null" else line[6:]
        elif hunk := BLOCK.match(line):
            a, b, c, d = (1 if n is None else int(n) for n in hunk.groups())
            left = b + d
            while left:  # the header says how many lines follow, so no content line is taken for a header
                left -= not next(lines).startswith("\\")
            if not any(size.match(path, pattern) for pattern in EXCLUDE):
                out.append(f"{path}:{c}-{c + d - 1}" if d else f"{path}:{a}-{a + b - 1} (removed lines, old file)")
    return out


def rulings(answer: str, count: int, numbers: list[str]) -> tuple[list[str], list[str]]:
    """(the ruling lines of a helper answer, why it is refused): exactly one valid line per block is accepted."""
    seen, lines, refused = set(), [], []
    for line in answer.splitlines():
        found = re.match(r"B(\d+)\b\s*([^\s|]*)\s*\|?\s*(.*)", line)
        if not found:
            continue
        n, word, reason = int(found.group(1)), found.group(2), found.group(3)
        lines.append(line)
        if not 1 <= n <= count:
            refused.append(f"B{n} names a block that does not exist")
        elif n in seen:
            refused.append(f"B{n} has two lines")
        elif word not in ("remove", "undo", "replace", "keep"):
            refused.append(f"B{n}: the word is not remove, undo, replace or keep")
        elif word == "keep" and not set(re.findall(r"\bC\d+\b", reason)) & set(numbers):
            refused.append(f"B{n}: a keep names no criterion number")
        elif word == "replace" and not re.search(r"smaller:\s*\S", reason):
            refused.append(f"B{n}: a replace has no `smaller:` part")
        seen.add(n)
    refused += [f"B{n} has no line" for n in range(1, count + 1) if n not in seen]
    return lines, refused


def read_lines(folder: Path, name: str) -> list[str]:
    """The lines of a regular file of a folder a model may have written to; none for a path through a link (the file
    or a folder above it), a path that leads out of the folder or a file that is not there."""
    path = folder / name
    if not path.is_file() or path.resolve() != folder.resolve() / name:  # this order: resolve raises on a link loop
        return []
    lines = path.read_bytes().decode(errors="replace").split("\n")  # as git counts: a form feed ends no line
    return [line.removesuffix("\r") for line in lines[:-1] + ([lines[-1]] if lines[-1] else [])]


def removed_parts(failed: Path, listed: list[str], ruled: list[str]) -> list[tuple[str, tuple[str, ...]]]:
    """(file, lines in the failed tree) of every block ruled `remove` or `undo` that names lines of that tree."""
    parts = []
    for line in ruled:
        number, word = re.match(r"B(\d+)\b\s*([^\s|]*)", line).groups()
        block = listed[int(number) - 1]
        if word in ("remove", "undo") and not block.endswith("(removed lines, old file)"):
            name, _, span = block.rpartition(":")
            first, last = map(int, span.split("-"))
            parts.append((name.rstrip("\t"), tuple(read_lines(failed, name.rstrip("\t"))[first - 1:last])))
    return parts


def came_back(run: dict) -> int:
    """How many removed parts the executor's folder holds again: more copies of their lines, one after the other,
    than the starting file holds. Blank lines alone never count."""
    if not any(call["role"] == "executor" for call in run["calls"]):
        return 0
    base = cases.export(*archive(run, "start"), Path(tempfile.mkdtemp(dir=run["home"])))  # no model has seen it
    total = 0
    for (name, block), ruled in Counter(run["removed"]).items():
        if not any(line.strip() for line in block):
            continue
        now, before = (sum(tuple(lines[n:n + len(block)]) == block for n in range(len(lines)))
                       for lines in (read_lines(run["home"] / "start", name), read_lines(base, name)))
        total += max(0, min(ruled, now - before))
    return total


def remove_first(run: dict) -> None:
    failed, given = run["home"] / "failed", run["case"]["inputs"]
    listed = blocks(failed, archive(run, "start")[1], archive(run, "failed")[1])
    if not listed:
        return
    text = prompt("helper", run["guard"], task=given["task_text"], constraints=given["constraints"],
                  criteria=given["criteria"], last=run["numbers"][-1], goal=run["goal"],
                  blocks="\n".join(f"B{n} {line}" for n, line in enumerate(listed, 1)),
                  old_text=OLD if "attempt-2.md" in run["replay"] else "")
    refused: list[str] = []
    for _ in range(2):
        again = "\n\nYour last answer was refused:\n" + "\n".join(refused) + "\n" if refused else ""
        lines, refused = rulings(ask(run, ("helper", "helper", text + again, READ, failed))[0]["text"],
                                 len(listed), run["numbers"])
        if not refused:
            run["rulings"] = [f"{line} | block {listed[int(line.split()[0][1:]) - 1]}" for line in lines]
            atomic_write(run["saved"] / "rulings.txt", "\n".join(run["rulings"]) + "\n")  # later calls have no block list
            run["removed"] = removed_parts(failed, listed, lines)  # read now: the executor step deletes this folder
            return
    raise Halt("rulings")


def checked(run: dict, answer: str) -> dict:
    """The parent check of one adviser answer: `fails` (empty when it passes), whether it is a valid dispute,
    how many blocking findings of the second review its rows cite, its steps and its `differs-by:` text."""
    failed, lines = run["home"] / "failed", answer.splitlines()
    trees = (archive(run, "start")[1], archive(run, "failed")[1])
    review = (run["case"]["inputs"]["attempts"]["2"]["review"] or "").splitlines()
    blocking = {n for n, line in enumerate(review, 1)
                if (found := counter.LINE.match(line)) and "sev=blocking" in counter.fields(found.group(2)).split()}

    def cited(text: str) -> list[tuple[str, int, int]]:
        """The citations of a text in one form: an evidence name without its folder is read as `.replay/<name>`.
        A word counts only when it has a folder or an extension, or names a file of the failed export or the start tree."""
        out = []
        for found in CITE.finditer(text):
            name = f".replay/{name}" if (name := found.group(1).removeprefix("./")) in run["replay"] else name
            if ("/" in name or re.search(r"[^/.]\.[A-Za-z]\w*$", name) or os.path.isfile(failed / name)  # no error on a long name
                    or cases.git(failed, "cat-file", "-t", f"{trees[0]}:{name}").stdout.strip() == b"blob"):
                out.append((name, int(found.group(2)), int(found.group(3) or found.group(2))))
        return out

    def holds(name: str, a: int, b: int) -> bool:
        path = failed / name
        if ".." in name.split("/") or name.startswith("/") or not os.path.isfile(path) or os.path.islink(path):
            return False
        if not name.startswith(".replay/") and cases.git(failed, "diff", "--quiet", *trees, "--", f":(literal){name}").returncode:
            return False
        text = path.read_text(errors="replace")
        count = text.count("\n") + (not text.endswith("\n") and bool(text))
        return 1 <= a <= b <= count or (text.endswith("\n") and 1 <= a <= count and b == count + 1)

    fails = [f"the citation {name}:{a}-{b} does not hold" for name, a, b in cited(answer) if not holds(name, a, b)]
    outcomes = [line.strip() for line in lines if line.strip() in ("outcome: ready", "outcome: dispute")]
    if len(outcomes) != 1:
        fails.append("not exactly one line `outcome: ready` or `outcome: dispute`")
    disputes = [line.partition(":")[2].strip(" `") for line in lines if line.startswith("dispute:")]
    about = cited(disputes[0]) if len(disputes) == 1 else []
    dispute = outcomes == ["outcome: dispute"] and len(disputes) == 1 and (
        disputes[0] in run["numbers"] or (len(about) == 1 and about[0][0] == ".replay/review-2.md"
                                          and about[0][1] == about[0][2] and about[0][1] in blocking))
    rows = [line for line in lines if re.match(r"C\d+\b", line)]
    first = next((at for at, line in enumerate(lines) if line.startswith("1.")), None)
    differs = next((line.partition(":")[2].strip() for line in lines if line.startswith("differs-by:")), "")
    if not dispute:  # a dispute that does not count is checked like a ready answer
        ids = [re.match(r"C\d+", row).group(0) for row in rows]
        if sorted(ids) != sorted(run["numbers"]):
            fails.append("the rows are not one per criterion number: " + ", ".join(ids))
        fails += ["the `differs-by:` line is missing or empty"] * (not differs) + ["no numbered steps"] * (first is None)
    last = next((at for at in range(first or 0, len(lines)) if re.match(r"differs-by:|dispute:|outcome:|C\d+\b", lines[at])),
                len(lines))
    return {"fails": fails, "dispute": dispute, "steps": "\n".join(lines[first or 0:last]).strip(), "differs": differs,
            "count": len({n for row in rows for name, a, b in cited(row) if name == ".replay/review-2.md"
                          for n in blocking if a <= n <= b})}


def advise(run: dict) -> None:
    failed, given = run["home"] / "failed", run["case"]["inputs"]
    text = prompt("adviser", run["guard"], task=given["task_text"], constraints=given["constraints"],
                  criteria=given["criteria"], last=run["numbers"][-1], evidence=", ".join(f"`{n}`" for n in run["replay"]),
                  passage=passage("retry-advice.md", run["guard"]), rulings=rulings_block(run["rulings"]))
    answers = dict(zip("ab", ask(run, ("adviser_a", "adviser_a", text, READ, failed),
                                 ("adviser_b", "adviser_b", text, READ, failed))))
    marks = {letter: checked(run, call["text"]) for letter, call in answers.items()}
    if all(mark["fails"] for mark in marks.values()):  # one more adviser, given the failed checks
        why = "\n".join(f"- answer {letter}: {fail}" for letter, mark in marks.items() for fail in mark["fails"])
        answers["c"] = ask(run, ("adviser_c", "adviser_a", f"{text}\n\nTwo earlier answers failed these checks:\n{why}\n",
                                 READ, failed))[0]
        marks = {"c": checked(run, answers["c"]["text"])}
    for letter, call in answers.items():
        atomic_write(run["saved"] / f"advice-3-{letter}.md", call["text"])
    run["passing"] = {letter: mark for letter, mark in marks.items() if not mark["fails"]}
    if not run["passing"]:
        raise Halt("advice-rejected")
    if any(mark["dispute"] for mark in run["passing"].values()):
        raise Halt("dispute")


def pick(run: dict) -> None:
    """The answer whose rows cite more blocking findings of the second review wins; a tie goes to adviser a."""
    passing = run["passing"]
    won = max(passing, key=lambda letter: (passing[letter]["count"], letter == "a"))
    lost = next((letter for letter in passing if letter != won), None)
    counts = [passing[letter]["count"] for letter in (won, lost) if letter]
    reason = ("critique adviser" if won == "c" else "only passing answer" if not lost
              else "tie, -a" if counts[0] == counts[1] else f"{counts[0]} vs {counts[1]} review findings cited")
    run["won"] = passing[won]
    run["pick"] = f"pick: advice-3-{won}.md; runner-up: {f'advice-3-{lost}.md' if lost else 'none'}; reason: {reason}"


def brief(run: dict) -> None:
    given = run["case"]["inputs"]
    run["brief"] = prompt("brief", run["guard"], pick=run["pick"], heading=given["task_text"].splitlines()[0],
                          criteria=given["criteria"], steps=run["won"]["steps"], rulings=rulings_block(run["rulings"]),
                          differs=run["won"]["differs"])
    atomic_write(run["saved"] / "brief.md", run["brief"])


def files(folder: Path) -> dict[str, Path]:
    """Every file and link under a folder by its path, leaving out the folder `.git` and the paths of EXCLUDE."""
    found = {}
    for top, folders, names in os.walk(folder):
        folders[:] = [name for name in folders if (top, name) != (str(folder), ".git")]
        for name in names + [name for name in folders if os.path.islink(os.path.join(top, name))]:
            path = Path(top, name)
            if not any(size.match(path.relative_to(folder).as_posix(), pattern) for pattern in EXCLUDE):
                found[path.relative_to(folder).as_posix()] = path
    return found


def execute(run: dict) -> None:
    home = run["home"]
    shutil.rmtree(home / "failed")
    start = cases.export(*archive(run, "start"), home / "start")
    replay(run, start)
    ask(run, ("executor", "executor", prompt("executor", run["guard"], brief=run["brief"]), "default", start))
    save_final(run)


def save_final(run: dict) -> None:
    """Count and save what the start folder holds against the start tree: after the executor, and after a repair."""
    home, saved = run["home"], run["saved"]
    start = home / "start"
    shutil.rmtree(saved / "final", ignore_errors=True)
    (saved / "deleted.json").unlink(missing_ok=True)
    # no version-control command runs inside the folder a model wrote to: the count compares two folders,
    # and the other one is exported here each time, so no model has had the chance to write into it
    base = cases.export(*archive(run, "start"), Path(tempfile.mkdtemp(dir=home)))
    run["added"] = {key: size.added_lines(base, start, EXCLUDE)[key] for key in ("total", "code", "tests", "chars")}
    before, after, secrets = files(base), files(start), known_secrets({})
    run["changed"] = sorted(set(before) - set(after))  # and, below, every file that was created or changed
    for name, path in after.items():  # only what the executor created or changed is saved, links as links
        old, kept = before.get(name), run["saved"] / "final" / name
        if path.is_symlink():
            if not (old and old.is_symlink() and os.readlink(old) == os.readlink(path)):
                kept.parent.mkdir(parents=True, exist_ok=True)
                os.symlink(os.readlink(path), kept)
                run["changed"].append(name)
        elif not (old and not old.is_symlink() and old.read_bytes() == path.read_bytes()
                  and not (old.stat().st_mode ^ path.stat().st_mode) & 0o111):
            data = path.read_bytes()
            for secret in secrets:
                data = data.replace(secret.encode(), REDACTED.encode())
            run["changed"].append(name)
            atomic_write(kept, data)
            kept.chmod(path.stat().st_mode & 0o777)  # an executable bit the executor set is part of its work
    atomic_write(run["saved"] / "deleted.json", json.dumps(sorted(set(before) - set(after)), indent=1) + "\n")


def repairable(answer: str) -> tuple[list[str], str]:
    """(the blocking finding lines of an in-run review, why no repair may run). Both are empty for a pass."""
    verdicts = re.findall(r"^verdict: *(pass|fail)[ \t]*$", answer, re.M)
    lines = [line for line in answer.splitlines() if "sev=blocking" in line]  # every one counts, also a repeated id
    places = [(found := counter.LINE.match(line)) and counter.place(found.group(2), True) for line in lines]
    if len(verdicts) != 1:
        return lines, "not exactly one verdict line"
    if verdicts[0] == "pass":
        return lines, "a pass with blocking findings" if lines else ""
    if not lines:
        return lines, "a fail without a blocking finding"
    if not all(places):
        return lines, "a blocking finding whose place or family cannot be read"
    if len({family for _, family in places}) > 5 or len({file for file, _ in places}) > 2:
        return lines, "more than 5 fault families or 2 files"  # today's limit of a repair round
    return lines, ""


def reviewed(run: dict, name: str) -> str:
    """One in-run review of the executor's folder; its answer is saved as `name`."""
    given = run["case"]["inputs"]
    text = prompt("review", run["guard"], task=given["task_text"], constraints=given["constraints"],
                  criteria=given["criteria"], files="\n".join(sorted(run["changed"])) or "(none)")
    answer = ask(run, ("reviewer", "reviewer", text, READ, run["home"] / "start"))[0]["text"]
    atomic_write(run["saved"] / name, answer)
    return answer


def review(run: dict) -> None:
    lines, reason = repairable(reviewed(run, "review-3.md"))
    run["findings"] = [] if reason else lines
    if reason:  # not the result line's reason: the review never decides whether the side is accepted
        atomic_write(run["saved"] / "review-reason.txt", reason + "\n")


def repair(run: dict) -> None:
    """At most one repair of a failed review within the limit, then one more review, which starts nothing."""
    if not run["findings"]:
        return
    text = prompt("fixer", run["guard"], brief=run["brief"], findings="\n".join(run["findings"]))
    atomic_write(run["saved"] / "fixer.md", text)  # before the call: a limit still leaves it there
    run["fixer"] = {"rulings_block": bool(run["rulings"]), "findings": len(run["findings"]),
                    "sha256": hashlib.sha256((run["saved"] / "fixer.md").read_bytes()).hexdigest()}
    ask(run, ("fixer", "fixer", text, "default", run["home"] / "start"))
    save_final(run)
    reviewed(run, "review-3b.md")


STEP = {"remove_first": remove_first, "advise": advise, "pick": pick, "brief": brief, "execute": execute,
        "review": review, "repair": repair}


def run_side(case: dict, side: str, repeat: int, plan: dict, folder: Path, work: Path, code: str) -> dict:
    """Run the steps of one side of one case and return its record: the fields of a result line, without
    `accepted` when the side built its final files. `case` holds `id`, `snapshots` (its row of
    `frozen/snapshots.json`) and `inputs` (the result of `cases.inputs`)."""
    settings, guard = seats(plan), InputGuard()
    run = {"case": case, "ids": settings["seats"], "limits": settings["limits"], "guard": guard, "folder": folder,
           "home": work / f"xsf-{code}", "saved": folder / "private/runs" / code, "calls": [], "rulings": [], "removed": [],
           "numbers": criteria_ids(case["inputs"]["criteria"]), "goal": goal(folder, case["id"], guard) if side == "B" else ""}
    record: dict = {"case": case["id"], "side": side, "repeat": repeat, "state": "valid", "reason": ""}
    try:
        failed = cases.export(*archive(run, "failed"), run["home"] / "failed")
        # both trees in one repository, made before any model call, for the changed blocks and the citations
        if cases.git(failed, "index-pack", "--stdin", data=archive(run, "start")[0].read_bytes()).returncode:
            raise ValueError(f"the start archive of {case['id']} cannot be loaded")
        run["replay"] = replay(run, failed)
        for step in STEPS_B if side == "B" else STEPS_A:
            STEP[step](run)
        record["added"] = run["added"]
    except Halt as halt:
        record["reason"] = halt.reason
        if halt.broken:
            record["state"] = "broken"
        else:
            record.update(accepted=False, added=dict.fromkeys(("total", "code", "tests", "chars"), 0))
    finally:
        try:
            back = came_back(run) if side == "B" and record["state"] == "valid" else 0
        finally:
            shutil.rmtree(run["home"], ignore_errors=True)
    calls = run["calls"]
    if record["state"] == "valid":
        record["repair"] = "fixer" in run  # true exactly when a fixer call started
        if record["repair"]:
            record["fixer"] = run["fixer"]
    record["calls"] = [{key: call[key] for key in ("role", "requested", "served", "tokens", "partial", "seconds")
                        if key != "tokens" or call["tokens"]} for call in calls]
    record["served"] = [call["served"] for call in calls if call["served"]]
    if record["state"] == "valid" or all(call["tokens"] for call in calls):
        record["tokens"] = {kind: sum(call["tokens"][kind] for call in calls if call["tokens"]) for kind in KINDS}
    record["seconds"] = round(sum(call["seconds"] for call in calls), 3)
    if side == "B":
        record["rulings"] = {"not_keep": sum(not re.match(r"B\d+\s+keep\b", line) for line in run["rulings"])}
        if record["state"] == "valid":
            record["rulings"]["came_back"] = back
    return record
