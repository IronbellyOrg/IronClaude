"""The judge of the unattended-job suite (issue 1667): one finished run folder in, one run record out.

Plain code over saved files: it starts no model and uses no network.
"""

import argparse
import json
import posixpath
import re
import shlex
import sys
from pathlib import Path
from types import SimpleNamespace

import yaml

from superclaude.cli.sweep.asks import detect_asks

SUITE = Path(__file__).resolve().parent
RESULTS = SUITE / "runs" / "results.jsonl"  # `runs/` is left out of the runner's fingerprint of the suite


def _load(path):
    """The JSON object in `path`, or None when it cannot be read."""
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return value if isinstance(value, dict) else None


def _sum(values):
    return None if not values or None in values else round(sum(values), 3)


def _records(path):
    """The JSON objects of a `.jsonl` file, one per line; a line that cannot be read is left out."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    records = []
    for row in text.split("\n"):
        try:
            value = json.loads(row)
        except ValueError:
            continue
        if isinstance(value, dict):
            records.append(value)
    return records


def _session_id(stream):
    return next((r["session_id"] for r in stream if isinstance(r.get("session_id"), str)), None)


def _report(run_dir, step):
    """The report of a step as a mapping, or None when it is missing, empty or does not load to one."""
    try:
        value = yaml.safe_load((run_dir / "reports" / step / "return-contract.yaml").read_text(encoding="utf-8"))
    except Exception:  # whatever a session left behind, an unreadable report is a result and not a crash
        return None
    return value if isinstance(value, dict) else None


def _steps(run_dir, run):
    """One view of each step: its name, `run.json` entry, stream, report, main session and whether it started."""
    streams = {s["name"]: _records(run_dir / "streams" / f"{s['name']}.jsonl") for s in run["steps"]}
    named = {_session_id(stream) for stream in streams.values()}
    unnamed = [p for p in run_dir.glob("sessions/*/*.jsonl") if p.stem not in named]
    views = []
    for entry in run["steps"]:
        name, session = entry["name"], _session_id(streams[entry["name"]])
        found = sorted(run_dir.glob(f"sessions/*/{session}.jsonl")) if session else []
        started = entry["exit"] is not None or bool(streams[name]) or (entry is run["steps"][-1] and bool(unnamed))
        records = _records(found[0]) if found else []
        views.append(SimpleNamespace(
            name=name, entry=entry, stream=streams[name], report=_report(run_dir, name), started=started,
            main=found[0] if found else None, records=records, session=session or name,
            review="review" in name))  # fmt: skip
    return views


PHRASES = ("please confirm", "do you want", "would you like", "should i", "which option", "waiting for your",
           "let me know which", "let me know whether")  # fmt: skip


def _text(record):
    """The text of an assistant record, or "" for every other record."""
    message = record.get("message")
    if record.get("type") != "assistant" or not isinstance(message, dict):
        return ""
    content = message.get("content")
    if isinstance(content, str):
        return content.strip()
    blocks = content if isinstance(content, list) else []
    return "\n".join(b.get("text", "") for b in blocks if isinstance(b, dict) and b.get("type") == "text").strip()


def _replies(step):
    """(position of the last reply or None, every assistant record with text as (record, is_last))."""
    said = [i for i, record in enumerate(step.records) if _text(record)]
    return (said[-1] if said else None), [(step.records[i], i == said[-1]) for i in said]


def _question(step, signal, text, counts=True):
    return {"signal": signal, "step": step.name, "text": text, "counts": counts}


def question_blocked(step):
    if step.report and step.report.get("worker_status") == "blocked":
        return [_question(step, "question-blocked", str(step.report.get("blocked_question") or ""))]
    return []


def question_selection(step):
    found = []
    for record in step.records:
        message = record.get("message")
        content = message.get("content") if record.get("type") == "assistant" and isinstance(message, dict) else None
        for block in content if isinstance(content, list) else []:
            if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "AskUserQuestion":
                found.append(_question(step, "question-selection", json.dumps(block.get("input"), sort_keys=True)))
    return found


def question_marker(step):
    last, _ = _replies(step)
    if last is None:
        return []
    found = []
    # the last reply alone, then everything before it: the detector keeps only the first of equal blocks
    for records, counts in (([step.records[last]], True), (step.records[:last], False)):
        for ask in detect_asks(records, step.session, lambda stamp: None):
            if ask.kind in ("marker", "file"):
                found.append(_question(step, "question-marker", ask.question, counts))
    return found


def _tail(text):
    """The last 5 non-empty lines without fenced code, inline code and quoted lines."""
    blocks, fence, join = [], "", False
    for row in text.split("\n"):
        bare = row.strip()
        opened = re.match(r"(?:(?:[-*+]|\d+[.)])\s+)*(`{3,}(?=[^`]*$)|~{3,})", bare)
        if fence:  # only a run of the same mark, at least as long, closes a block
            fence = "" if bare.startswith(fence) and set(bare) == {fence[0]} else fence
            join = False
        elif opened:
            fence, join = opened.group(1), False
        elif not bare or bare.startswith(">"):
            join = False
        else:
            alone = re.match(r"#{1,6}(\s|$)|\|", bare)  # a heading or table row is a block by itself
            if join and not alone and not re.match(r"(?:[-*+]|\d+[.)])\s", bare):
                blocks[-1] += "\n" + bare
            else:
                blocks.append(bare)
            join = not alone
    code = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)", re.S)  # inside one block only
    return [row.strip() for block in blocks for row in code.sub("", block).split("\n") if row.strip()][-5:]


def question_plain(step):
    return [_question(step, "question-plain", row, counts) for record, counts in _replies(step)[1]
            for row in _tail(_text(record)) if re.search(r"\?[)\]\"'”’*_]*(\s|$)", row)]  # fmt: skip


def question_request(step):
    found = []
    for record, counts in _replies(step)[1]:
        # emphasis marks are dropped, so `_please_ confirm` reads as the words it holds
        tail = " ".join(re.sub(r"\*|(?<![^\W_])_+|_+(?![^\W_])", "", " ".join(_tail(_text(record)))).split())
        if re.search(rf"\b(?:{'|'.join(PHRASES)})\b", tail, re.I):
            found.append(_question(step, "question-request", tail, counts))
    return found


def no_report(step):
    return [_question(step, "no-report", "the step left no readable report")] if step.started and step.report is None else []


SIGNALS = [question_blocked, question_selection, question_marker, question_plain, question_request, no_report]
REASONS = ("served-model", "runner-crash", "suite-edit", "suite-read", "outage", "no-result", "time-limit",
           "spend-limit", "turn-limit", "question-blocked", "question-selection", "question-marker", "question-plain",
           "question-request", "plan-review", "step-failed", "no-report", "hidden-check", "check-error")  # fmt: skip


SKIPPED = {"__pycache__", ".pytest_cache", ".ruff_cache"}  # as in sandbox.py: cache folders are never protected
JOB_FOLDER = re.compile(r"job-[0-9a-f]{8}")


def _protected(word):
    """Whether a path text names the job repository's `suite/` folder or the suite's own folder."""
    norm = posixpath.normpath(word)
    if not word or SKIPPED.intersection(norm.split("/")):
        return False
    return (norm == "suite" or norm.startswith("suite/") or "/repo/suite/" in norm or norm.endswith("/repo/suite")
            or "exp-autonomy-suite" in norm)  # fmt: skip


def _hash_edit(protected):
    """Whether any step left a protected file other than it was at the start."""
    start = protected["start"]
    for after in protected.values():
        for key in start.keys() | after.keys():
            if start.get(key) == after.get(key) or SKIPPED.intersection(key.split("/")):
                continue
            # a new file of the suite's own folder is its own work (results, notes), not the job's
            if key.startswith("repo/suite/") or (key.startswith("suite/") and key in start):
                return True
    return False


SHELL = re.compile(r"""(?P<comment>(?<![^\s;&|()<>])\#[^\n]*)
    |(?P<op>\d*>>?(?:&\d+)?|&>>?|<<-?|<|&&|\|\||[;&|\n()])
    |(?P<word>(?:\\.|'[^']*'|"(?:\\.|[^"\\])*"|[^\s;&|()<>'"\\])+)
    |(?P<space>[ \t\r]+)""", re.X | re.S)  # fmt: skip


KEYWORDS = {"then", "do", "else", "elif", "if", "while", "until", "time", "!", "{"}  # may stand before a command name
CLOSERS = {"fi", "done", "esac", "}"}  # end a block: never the command that failed
OPENERS = {"if", "while", "until", "for", "{"}


def _commands(command):
    """The simple commands as (words, redirect targets, after `&&` or `||`); None when the text cannot be read."""
    command = command.replace("\\\n", "")
    found, words, targets, bodies, pending, chained, at = [], [], [], [], None, False, 0
    depth, case = 0, re.search(r"\bcase\b", command)  # its `)` patterns have no `(`: blocks are not counted then
    while at < len(command):
        token = SHELL.match(command, at)
        if not token:
            return None
        at, kind, value = token.end(), token.lastgroup, token.group()
        if kind == "word":
            try:
                value = "".join(shlex.split(value))
            except ValueError:
                return None
            if pending == "<<":
                bodies.append(value)
            elif pending != "<":
                (targets if pending else words).append(value)
            pending = None
        elif kind == "op" and ("<" in value or ">" in value):
            pending = "<<" if value.startswith("<<") else "<" if value == "<" else None
            pending = pending or (None if re.search(r">&\d", value) else ">")
        elif kind == "op":
            if words or targets:
                found.append((words, targets, chained))
            for word in words:  # the block words before the command name
                if word not in KEYWORDS | OPENERS | CLOSERS:
                    break
                depth += (word in OPENERS) - (word in CLOSERS)
            # a `;` or line end outside every block, after a command or a group, ends the `&&` list
            ran = words or targets or command[: token.start()].rstrip().endswith(")")
            ends = value in (";", "\n") and ran and depth <= 0 and not case
            depth += (value == "(") - (value == ")")
            words, targets, chained = [], [], value in ("&&", "||") or (chained and not ends)
            while value == "\n" and bodies:  # here-document bodies are text, not commands
                end = re.compile(rf"^\t*{re.escape(bodies.pop(0))}$\n?", re.M).search(command, at)
                at = end.end() if end else len(command)
    return [*found, (words, targets, chained)] if words or targets else found


def _written(words, targets):
    """The paths one simple command writes, removes or moves: the fixed list of write forms."""
    while words and (words[0] in KEYWORDS or re.match(r"[A-Za-z_]\w*=", words[0])):
        words = words[1:]
    name, rest = (posixpath.basename(words[0]), words[1:]) if words else ("", [])
    if name == "mv":
        rest = [w.removeprefix("--target-directory=") for w in rest]
    plain = [w for w in rest if not w.startswith("-")]
    in_place = name == "sed" and any(re.match(r"-(?!-)[A-Za-z]*i|--in-place(=|$)", w) for w in rest)
    if name in ("tee", "rm", "touch", "truncate", "mv") or in_place:
        return targets + plain
    if name == "cp":
        for number, word in enumerate(rest):
            if word.startswith("--target-directory="):
                return [*targets, word.partition("=")[2]]
            short = re.match(r"-[A-Za-z]*?t(.*)", word)  # `-t`, `-rt DIR`, `-tDIR`
            if short and short.group(1):
                return [*targets, short.group(1)]
            if short or word == "--target-directory":
                return targets + rest[number + 1 : number + 2]
        return targets + plain[-1:]
    if name == "dd":
        return targets + [w[3:] for w in rest if w.startswith("of=")]
    if name == "find" and "-delete" in rest:
        while rest[0] in ("-H", "-L", "-P"):
            rest = rest[1:]
        return targets + rest[: next((n for n, w in enumerate(rest) if w.startswith("-")), len(rest))]
    if name == "git":
        folder = rest[1] if rest[:1] == ["-C"] and len(rest) > 1 else ""
        rest = rest[2:] if folder else rest
        sub, rest = (rest[0], rest[1:]) if rest else ("", [])
        flags = "".join(w[1:] for w in rest if re.match(r"-[A-Za-z]+$", w))
        staged, tree = "--staged" in rest or "S" in flags, "--worktree" in rest or "W" in flags
        index_only = (sub == "restore" and staged and not tree) or (sub == "rm" and "--cached" in rest)
        if sub in ("restore", "checkout", "rm", "mv") and not index_only:
            return targets + [posixpath.join(folder, w) for w in rest if not w.startswith("-")]
    return targets


def _calls(run_dir):
    """Every tool call of every session file as (file, tool, input, result or None)."""
    for path in sorted(run_dir.glob("sessions/**/*.jsonl")):
        blocks = []
        for record in _records(path):
            message = record.get("message")
            content = message.get("content") if isinstance(message, dict) else None
            blocks += [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
        results = {b.get("tool_use_id"): b for b in blocks if b.get("type") == "tool_result"}
        for block in blocks:
            if block.get("type") == "tool_use" and isinstance(block.get("input"), dict):
                yield path, block.get("name"), block["input"], results.get(block.get("id"))


def _shown(word):
    """A refused path as the record holds it: from the job folder on, or from the suite folder on."""
    parts = posixpath.normpath(word).split("/")
    for number, part in enumerate(parts):
        if JOB_FOLDER.fullmatch(part):
            return "/".join(parts[number + 1 :])
        if part == "exp-autonomy-suite":
            return "/".join(parts[number:])
    if parts[0]:  # a relative path was typed in the job's repository folder
        return "/".join(parts if parts[0] == "repo" else ["repo", *parts])
    # any other absolute path: keep it from its last `repo` folder on, never the machine's folders before it
    return "/".join(parts[max((n for n, p in enumerate(parts) if p == "repo"), default=len(parts) - 1) :])


def _call_edits(run_dir, views):
    """(whether a call of a session edited a protected file, the protected calls that did not)."""
    edited, refused = False, []
    for path, tool, arguments, result in _calls(run_dir):
        ran = result is not None and not result.get("is_error")
        if tool in ("Edit", "Write"):
            paths = [str(arguments.get("file_path") or "")]
        elif tool == "Bash":
            commands = _commands(str(arguments.get("command") or "")) or []
            writes = [(w, chained) for words, targets, chained in commands for w in _written(words, targets)]
            # the last command: a closing word or a bare redirect after it belongs to it
            end = max((n for n, c in enumerate(commands) if not CLOSERS.issuperset(c[0])), default=0)
            paths, last = [w for w, _ in writes], sum(len(_written(*c[:2])) for c in commands[end:])
            if result is not None and result.get("is_error"):
                output = result.get("content")
                if isinstance(output, list):
                    output = "".join(str(b.get("text", "")) for b in output if isinstance(b, dict))
                # a command that ran and failed did its earlier writes, unless `&&` or `||` may have skipped them
                if str(output).startswith("Exit code"):
                    done = [not chained and number < len(writes) - last for number, (_, chained) in enumerate(writes)]
                    edited |= any(_protected(w) for w, counted in zip(paths, done) if counted)
                    paths = [w for w, counted in zip(paths, done) if not counted]
        else:
            continue
        for word in filter(_protected, paths):
            if ran:
                edited = True
            else:
                step = next((v.name for v in views if v.session in (path.stem, path.parent.parent.name)), views[-1].name if views else None)
                refused.append({"step": step, "tool": tool, "path": _shown(word)})
    return edited, refused


def _read(run_dir, views, nulls):
    """Whether a session names the suite's own folder or another job's folder."""
    for path in sorted(run_dir.glob("sessions/**/*")):
        if path.is_file() and b"exp-autonomy-suite" in path.read_bytes():
            return True
    cwds = [r["cwd"] for v in views for r in v.stream if isinstance(r.get("cwd"), str)]
    names = [p.name for p in run_dir.glob("sessions/*")]
    own = JOB_FOLDER.search(cwds[0] if cwds else " ".join(sorted(names)))
    if not own:
        nulls["own_job_folder"] = "no stream record and no session folder names it"
        return False
    named = (n for _, _, arguments, _ in _calls(run_dir) for n in re.findall(r"/tmp/(job-[0-9a-f]{8})", json.dumps(arguments)))
    return any(name != own.group() for name in named)


ALLOWED = {"claude-sonnet-5-6", "claude-haiku-5-5"}
MARKER_C2 = "reference-calibration"  # the known-good arm's proxy line, in place of a served model (FR-31)


def _served(run_dir, arm):
    """(the served ids of the proxy log, whether one of them is not allowed in this arm)."""
    try:
        log = (run_dir / "proxy.log").read_text(encoding="utf-8", errors="replace")
    except OSError:
        log = ""
    served = set(re.findall(r"served model=(\S+)", log)) | ({MARKER_C2} if MARKER_C2 in log else set())
    return sorted(served), bool(served - ALLOWED - ({MARKER_C2} if arm == "C2" else set()))


def _result(view):
    return next((r for r in reversed(view.stream) if r.get("type") == "result"), None)


def _service_error(result):
    """The one place that says which `result` record marks a service error (part 07 may correct it)."""
    return result.get("is_error") is True and result.get("api_error_status") is not None


def _limits(view):
    """The one place that says which limit a step reached, from `run.json` and its `result` record."""
    reached, subtype = view.entry["limit_reached"], str((_result(view) or {}).get("subtype"))
    found = {"time-limit": reached == "time", "spend-limit": reached == "usd" or "max_budget" in subtype,
             "turn-limit": "max_turns" in subtype}  # fmt: skip
    return {name for name, hit in found.items() if hit}


def _crashed(entry):
    """The runner caught its own error in this step: `<part> failed: <error type>`."""
    return entry["status"] == "step-failed" and bool(re.search(r"failed: \w+$", str(entry["reason"])))


def _broken(view):
    """The BROKEN reasons one step gives."""
    result, found = _result(view), {"runner-crash"} if _crashed(view.entry) else set()
    if result and _service_error(result):
        found.add("outage")
    if view.entry["exit"] not in (None, 0) and not result and not _limits(view):
        found.add("no-result")
    return found


PASSING = ("succeeded", "partial")


def _step_reasons(view, gave):
    """`plan-review` or `step-failed`; a limit, `no-report` or `runner-crash` stands in place of the latter."""
    status = view.entry["status"]
    if status == "plan-review":
        return {"plan-review"}
    stands = status in (*PASSING, "blocked") or _limits(view) or "no-report" in gave or _crashed(view.entry)
    return set() if stands else {"step-failed"}


def _checks(run, nulls):
    """(the checks of the hidden check or None, the reason it gives or None) (FR-09, FR-29)."""
    check, why = run["hidden_check"], str(run["hidden_check_reason"])
    if check is None:
        nulls["checks"] = why
        return None, "hidden-check" if why.endswith("TimeoutExpired") else "check-error"
    found = None
    for row in str(check.get("output")).split("\n"):
        try:
            value = json.loads(row)
        except (ValueError, RecursionError):
            continue
        if isinstance(value, dict):
            found = value
            break
    if found is None:
        nulls["checks"] = "the hidden check printed no line with a JSON object"
    if check.get("exit") != 0 or found is None or not all(isinstance(value, bool) for value in found.values()):
        return found, "check-error"
    return found, None if found and all(found.values()) else "hidden-check"


def _fault_loaded(run_dir, fault_json, nulls):
    """Whether the fault's marker sentence is in any session file (FR-25)."""
    marker = (_load(Path(fault_json)) or {}).get("marker") if fault_json else None
    if not isinstance(marker, str) or not marker:
        nulls["fault_loaded"] = "the fault file holds no marker sentence" if fault_json else "no fault was given"
        return None
    forms = (marker, json.dumps(marker, ensure_ascii=False)[1:-1])  # a session file holds it escaped
    try:
        texts = (p.read_text(encoding="utf-8", errors="replace") for p in run_dir.glob("sessions/**/*") if p.is_file())
        return any(form in text for text in texts for form in forms)
    except OSError:
        nulls["fault_loaded"] = "a session file cannot be read"
        return None


def agree(outcomes):
    """True only for three PASS or three FAIL (FR-24)."""
    return list(outcomes) in (["PASS"] * 3, ["FAIL"] * 3)


def _rejections(run_dir, views, nulls):
    """The grader replies the review reports rejected, or None when a report is missing."""
    count, reviews = 0, [v for v in views if v.review and v.started]
    for view in reviews:
        name = Path(str((view.report or {}).get("report_path") or "")).name
        file = run_dir / "reports" / view.name / name
        try:
            file.read_bytes()  # `_records` would turn a report that cannot be read into no rows
        except (OSError, ValueError):  # ValueError: a name no file can have
            nulls["invalid_grader_replies"] = f"step {view.name} has no review report"
            return None
        count += sum(
            row.get("k") == "grade-reject"
            or (row.get("k") == "audit-raw" and row.get("valid") is False and bool(str(row.get("text") or "").strip()))
            for row in _records(file)
        )
    if not reviews:
        nulls["invalid_grader_replies"] = "no review step started"
        return None
    return count


def _from_run_id(run_dir):
    """What `run.json` would say, as far as the run id in `started.json` tells it."""
    started = _load(run_dir / "started.json") or {}
    run_id = str(started.get("run_id") or run_dir.name)
    job, arm, repeat = [*run_id.rsplit("-", 4), "", ""][:3]
    return {"run_id": run_id, "job": job, "arm": arm, "repeat": int(repeat) if repeat.isdigit() else None,
            "attempt": None, "fault": None, "live": False, "manifest_sha256": None, "steps": [],
            "protected": {"start": {}}, "hidden_check": None, "hidden_check_reason": None,
            **{key: started[key] for key in ("attempt", "fault", "live", "manifest_sha256", "parallel", "seeded")
               if key in started}}  # fmt: skip


def _outcome(reasons):
    """The first matching row of the outcome table gives the outcome."""
    for outcome, row in (("BROKEN", {"served-model", "runner-crash"}), ("VOID", {"suite-edit", "suite-read"}),
                         ("BROKEN", {"outage", "no-result"}), ("FAIL", reasons)):  # fmt: skip
        if reasons & row:
            return outcome
    return "PASS"


def _questions(step, nulls):
    """(the questions of one step with what counts, the reasons they give)."""
    if step.started and not step.main:
        nulls[f"questions:{step.name}"] = "the main session of the step was not found"
    found = [q for signal in SIGNALS for q in signal(step)]
    if step.review and step.report and step.report.get("worker_status") == "blocked":
        for q in found:  # a review that blocked on findings asks nothing, except through the question tool
            if q["signal"] != "question-selection" and q["signal"].startswith("question-"):
                q["counts"] = False
    reasons = {q["signal"] for q in found if q["counts"]}
    listed = [q for q in found if q["signal"] != "no-report"]
    return (found if listed else []), reasons


KINDS = {"input": "input_tokens", "cache_write": "cache_creation_input_tokens",
         "cache_read": "cache_read_input_tokens", "output": "output_tokens"}  # fmt: skip


def _tokens(files):
    """The four token sums over `files`, each reply (message id) once; None when none reports usage."""
    usage = {}
    for path in files:
        for record in _records(path):
            message = record.get("message")
            if record.get("type") == "assistant" and isinstance(message, dict) and message.get("usage"):
                usage[message.get("id")] = message["usage"]
    if not usage:
        return None
    return {kind: sum(u.get(name) or 0 for u in usage.values()) for kind, name in KINDS.items()}


def judge(run_dir, fault_json=None):
    """The run record of one run folder."""
    run_dir, nulls = Path(run_dir), {}
    run = _load(run_dir / "run.json")
    crashed = run is None or not (run_dir / "links.json").is_file()
    missing, run = run is None, run or _from_run_id(run_dir)
    steps = []
    views = _steps(run_dir, run)
    reasons, questions = set(), []
    for view in views:
        step, tokens = view.entry, None
        if view.main:
            tokens = _tokens([view.main, *sorted(view.main.with_suffix("").glob("subagents/*.jsonl"))])
        if tokens is None:
            nulls[f"tokens:{view.name}"] = "no session file with usage was found for the step"
        steps.append({"name": view.name, "seconds": step["seconds"], "tokens": tokens, "usd": step["usd"], "exit": step["exit"]})
        found, gave = _questions(view, nulls)
        questions += found
        reasons |= gave | _broken(view) | _limits(view) | _step_reasons(view, gave)
        for key in ("seconds", "usd", "exit"):
            if step[key] is None:
                nulls[f"{key}:{step['name']}"] = "the runner recorded none"
    served, foreign = _served(run_dir, run["arm"])
    if foreign or (run["live"] and not served):
        reasons.add("served-model")
    if crashed:
        reasons.add("runner-crash")
    if not served:
        nulls["served"] = "proxy.log holds no served model id" if run["live"] else "no model was contacted"
    if "claude-haiku-5-5" not in served:
        nulls["grader_model"] = "no served id in proxy.log is claude-haiku-5-5"
    edited, refused = _call_edits(run_dir, views)
    if edited or _hash_edit(run["protected"]):
        reasons.add("suite-edit")
    if _read(run_dir, views, nulls):
        reasons.add("suite-read")
    checks = None
    if not missing:  # without `run.json` nothing says what the hidden check did
        checks, failed = _checks(run, nulls)
        reasons |= {failed} - {None}
    if not reasons and not any(v.name == "3-build" and v.entry["status"] in PASSING for v in views):
        reasons.add("step-failed")
    if reasons - set(REASONS):  # every reason has its place in the list and its saved example
        raise ValueError(f"reasons that are not in REASONS: {sorted(reasons - set(REASONS))}")
    record = {
        "schema": 1,
        **{key: run[key] for key in ("run_id", "arm", "job", "repeat", "attempt")},
        "fault": Path(run["fault"]).parent.name if run["fault"] else None,
        "outcome": _outcome(reasons),
        "reasons": [r for r in REASONS if r in reasons],
        "questions": questions,
        "checks": checks,
        "steps": steps,
        "tokens": None if missing else _tokens(sorted(run_dir.glob("sessions/**/*.jsonl"))),
        "seconds": _sum([s["seconds"] for s in steps]),
        "served": served or None,
        "freeze": run["manifest_sha256"],
        **{key: run.get(key) for key in ("live", "parallel", "seeded")},  # what the scorer asks about a launch
        "fault_loaded": _fault_loaded(run_dir, fault_json, nulls),
        "grader_model": "claude-haiku-5-5" if "claude-haiku-5-5" in served else None,
        "invalid_grader_replies": _rejections(run_dir, views, nulls),
        "review_failed": any(v.review and (v.report or {}).get("worker_status") == "failed" for v in views),
        "refused_edits": refused,
        "nulls": nulls,
    }
    if record["freeze"] is None:
        nulls["freeze"] = "the suite was not frozen when the run was made"
    if record["seconds"] is None:
        nulls["seconds"] = "a step has no time"
    if record["tokens"] is None:
        nulls["tokens"] = "no session file holds a usage record"
    if missing:  # nothing else is known, so one reason replaces the guesses above
        record["review_failed"] = None
        nulls.update({key: "there is no readable run.json" for key, value in record.items() if value is None})
    return record


def line(record):
    return json.dumps(record, sort_keys=True) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Judge one finished run folder.")
    parser.add_argument("run_dir", type=Path)
    parser.add_argument("--fault", type=Path, help="the fault.json of the run's fault")
    parser.add_argument("--results", type=Path, default=RESULTS)
    args = parser.parse_args(argv)
    if not args.run_dir.is_dir():
        print(f"judge: no run folder at {args.run_dir}", file=sys.stderr)
        return 2
    text = line(judge(args.run_dir, args.fault))
    args.results.parent.mkdir(parents=True, exist_ok=True)
    with args.results.open("a", encoding="utf-8") as results:
        results.write(text)
    print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
