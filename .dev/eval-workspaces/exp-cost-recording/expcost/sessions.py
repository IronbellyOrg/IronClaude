"""Reader of saved client session files and helper files.

Returns ids, model names, numbers and timestamps only, never message text.
"""

import functools
import json
import posixpath
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

# Types the survey of real session files found beyond the planned list (Task 2); passed over like the others.
SURVEY_TYPES = ("fork-context-ref",)
KNOWN_TYPES = (
    "assistant", "user", "cost-state", "api-request", "api-request-blob", "api-request-shape",
    "api-request-route", "attachment", "system", "last-prompt", "custom-title", "ai-title",
    "agent-name", "mode", "permission-mode", "file-history-snapshot", "file-history-delta",
    "atis-latch", "tools-used", "call-started", "queue-operation", "pr-link", "session-owner",
    "declined-call",
) + SURVEY_TYPES
SYNTHETIC = "<synthetic>"
# (output name, name in a reply's usage)
COUNTS = (
    ("tokens_in", "input_tokens"),
    ("tokens_cache_read", "cache_read_input_tokens"),
    ("tokens_cache_write", "cache_creation_input_tokens"),
    ("tokens_out", "output_tokens"),
)
TOKEN_NAMES = tuple(name for name, _ in COUNTS)


class UsageError(Exception):
    """A session file line the reader refuses. The message names the file, the line and a type or id, never text."""


def records(path):
    """Yield (line number, record) for every line of a session file or helper file."""
    name = Path(path).name
    with open(path, "rb") as handle:
        for number, line in enumerate(handle, 1):
            try:
                record = json.loads(line.decode("utf-8"))
            except ValueError:
                raise UsageError(f"{name}:{number}: line is not valid JSON") from None
            if not isinstance(record, dict):
                raise UsageError(f"{name}:{number}: record is not a mapping")
            kind = record.get("type")
            if not isinstance(kind, str):
                raise UsageError(f"{name}:{number}: record has no type")
            if kind not in KNOWN_TYPES:
                raise UsageError(f"{name}:{number}: unknown record type {kind}")
            yield number, record


def _reply_line(name, number, record):
    """The checked values of one reply line, or None for a client notice."""
    message = record.get("message")
    if not isinstance(message, dict):
        raise UsageError(f"{name}:{number}: reply line has no message")
    if message.get("model") == SYNTHETIC:
        return None
    for field, holder in (("message.id", message.get("id")), ("timestamp", record.get("timestamp")),
                          ("requestedModel", record.get("requestedModel")), ("message.model", message.get("model"))):
        if not isinstance(holder, str) or not holder:
            raise UsageError(f"{name}:{number}: reply line has no {field}")
    usage = message.get("usage")
    if not isinstance(usage, dict):
        raise UsageError(f"{name}:{number}: reply line has no usage")
    counts = {}
    for out_name, usage_name in COUNTS:
        if usage_name not in usage:
            raise UsageError(f"{name}:{number}: reply line has no {usage_name}")
        value = usage[usage_name]
        if isinstance(value, bool) or not isinstance(value, int):
            raise UsageError(f"{name}:{number}: {usage_name} is not a whole number")
        if value < 0:
            raise UsageError(f"{name}:{number}: {usage_name} is negative")
        counts[out_name] = value
    return message["id"], record["requestedModel"], message["model"], record["timestamp"], counts


def replies(path):
    """One mapping per reply id of a session file or helper file; the last line's counts are used."""
    name = Path(path).name
    found = {}
    for number, record in records(path):
        if record["type"] != "assistant":
            continue
        line = _reply_line(name, number, record)
        if line is None:
            continue
        reply_id, requested, served, stamp, counts = line
        reply = found.get(reply_id)
        if reply is None:
            found[reply_id] = {
                "call_id": reply_id, "requested_model": requested, "served_model": served, **counts,
                "first_ts": stamp, "last_ts": stamp, "file": name,
            }
            continue
        if reply["requested_model"] != requested or reply["served_model"] != served:
            raise UsageError(f"{name}:{number}: reply {reply_id} names two different models")
        for out_name in TOKEN_NAMES:
            if counts[out_name] < reply[out_name]:
                raise UsageError(f"{name}:{number}: {out_name} of reply {reply_id} falls")
        reply.update(counts)
        reply["first_ts"] = min(reply["first_ts"], stamp)
        reply["last_ts"] = max(reply["last_ts"], stamp)
    return list(found.values())


def merge_replies(lists):
    """Join the reply lists of several files; every reply id is in the result exactly once."""
    merged = {}
    for replies_of_file in lists:
        for reply in replies_of_file:
            kept = merged.get(reply["call_id"])
            if kept is None:
                merged[reply["call_id"]] = dict(reply)  # an own copy: the lists given are never changed
                continue
            where = f"reply {reply['call_id']} in {kept['file']} and {reply['file']}"
            if (kept["requested_model"], kept["served_model"]) != (reply["requested_model"], reply["served_model"]):
                raise UsageError(f"{where}: copies name different models")
            first, last = min(kept["first_ts"], reply["first_ts"]), max(kept["last_ts"], reply["last_ts"])
            if all(reply[name] >= kept[name] for name in TOKEN_NAMES):
                if any(reply[name] > kept[name] for name in TOKEN_NAMES):
                    kept = merged[reply["call_id"]] = dict(reply)
            elif not all(kept[name] >= reply[name] for name in TOKEN_NAMES):
                raise UsageError(f"{where}: copies have crossed counts")
            kept["first_ts"], kept["last_ts"] = first, last
    return list(merged.values())


def running_totals(path):
    """Every running total of a session file in file order: its line number and the four counts per requested model."""
    name = Path(path).name
    totals = []
    for number, record in records(path):
        if record["type"] != "cost-state":
            continue
        usage = record.get("modelUsage")
        if not isinstance(usage, dict):
            raise UsageError(f"{name}:{number}: running total has no modelUsage")
        by_model = {}
        for model, counts in usage.items():
            try:
                by_model[model] = {
                    "tokens_in": counts["inputTokens"], "tokens_cache_read": counts["cacheReadInputTokens"],
                    "tokens_cache_write": counts["cacheCreationInputTokens"], "tokens_out": counts["outputTokens"],
                }
            except (KeyError, TypeError):
                raise UsageError(f"{name}:{number}: running total lacks a count") from None
        totals.append({"line": number, "by_model": by_model})
    return totals


# A task record line inside a text. The id form is the one of refs/ledger.md.
RECORD_LINE_PATTERN = re.compile(
    r"(?<![0-9A-Za-z.-])(?:T(?P<id>[0-9A-Za-z.-]+): "
    r"(?P<kind>start sha=|complete verdict=|blocked verdict=|retry n=|halt review=|Ruling: )"
    r"|FINAL: (?:pass |issues ))"
)


def record_lines(text):
    """Every task record line in a text, in order, as (task id, kind); the task id of a FINAL line is empty."""
    return [
        (match.group("id"), match.group("kind").split()[0].rstrip(":").lower()) if match.group("id") else ("", "final")
        for match in RECORD_LINE_PATTERN.finditer(text)
    ]


_WORD = r"""(?:"[^"]*"|'[^']*'|[^\s;&|<>()"'])+"""
_REDIRECT = re.compile(r">>?\s*(" + _WORD + ")")
_TEE = re.compile(r"(?<![\w./-])tee((?:[ \t]+" + _WORD + ")+)")
_CD = re.compile(r"(?:^|[\s;&|(])cd\s")
_VARIABLE = re.compile(r"\$(?:\{(\w+)\}|(\w+))")
_COMMAND_WORD = r"(?<![\w./-])"
# Tried on each part of a shell command (split at ; && || | and line ends).
CLIENT_START_PATTERNS = tuple(re.compile(pattern) for pattern in (
    _COMMAND_WORD + r"claude(?![\w./-])(?:\s+\S+)*?\s+(?:-p|--print)(?=\s|$)",
    _COMMAND_WORD + r"codex(?![\w./-])(?:\s+\S+)*?\s+exec(?=\s|$)",
    _COMMAND_WORD + r"superclaude(?:\s+[^-\s]\S*)*?\s+run(?=\s|$)",
    _COMMAND_WORD + r"curl(?![\w./-]).*(?:/v1/messages|/v1/chat/completions|/v1/responses)",
))
_PART = re.compile(r";|&&|\|\||\||\n")
UNKNOWN = "unknown"


def _unquote(word):
    return word.replace('"', "").replace("'", "")


def _is_record(target):
    return target == "progress.md" or target.endswith("/progress.md")


def _expand(text, before, depth=0):
    """`text` with every `$NAME` and `${NAME}` replaced by the value the command assigns before the write.

    A value may name variables assigned earlier in the same command; they are read as they stood before that
    value's own assignment. Raises LookupError for a variable the command does not set, an empty value or a
    chain deeper than five.
    """
    def value_of(variable):
        name = variable.group(1) or variable.group(2)
        found = list(re.finditer(r"(?:^|[\s;&|(])" + name + "=(" + _WORD + ")?", before))
        value = _unquote(found[-1].group(1) or "") if found else ""
        if depth >= 5 or not value:
            raise LookupError(name)
        return _expand(value, before[:found[-1].start()], depth + 1)

    return _VARIABLE.sub(value_of, text)


def _resolve(target, before, cwd):
    """The full path of a write target, or `unknown`. `before` is the command text ahead of the write."""
    try:
        target = _expand(target, before)
    except LookupError:
        return UNKNOWN
    if "$" in target or "`" in target or target.startswith("~"):
        return UNKNOWN
    if not target.startswith("/"):
        if _CD.search(before) or not isinstance(cwd, str) or not cwd.startswith("/"):
            return UNKNOWN
        target = cwd + "/" + target
    return posixpath.normpath(target)


def _bash_write(command):
    """(position, target) of the first write to a task record in a shell command, or None."""
    found = []
    for match in _REDIRECT.finditer(command):
        target = _unquote(match.group(1))
        if target.endswith("progress.md"):
            found.append((match.start(), target))
    for match in _TEE.finditer(command):
        for word in re.findall(_WORD, match.group(1)):
            target = _unquote(word)
            if not target.startswith("-") and target.endswith("progress.md"):
                found.append((match.start(), target))
    return min(found) if found else None


_RUNNER = r"(?:(?:bash|sh|zsh|source|\.)(?:\s+-\S+)*\s+)?"


def _uses(command, name):
    """Whether a shell command runs the file `name`, or passes its text on while writing a record itself.

    Runs: the file is the command word of a command part, or follows `bash`, `sh`, `zsh`, `source` or `.` there.
    Passes on: the file is an operand of `cat` or the source of a `<`, in the same statement as a record write
    (statements end at `;`, `&&`, `||`, a lone `&` and line ends; a single `|` joins).
    """
    if name not in command:  # both patterns hold the name as written, so most commands need no pattern at all
        return False
    runs, passed = _use_patterns(name)
    if any(runs.match(part) for part in _PART.split(command)):
        return True
    return any(
        passed.search(statement) and _bash_write(statement) is not None
        for statement in re.split(r";|&&|\|\||\n|(?<![>&])&(?![>&])", command)
    )


@functools.lru_cache(maxsize=4096)
def _use_patterns(name):
    """The two patterns of `_uses` for one file name, built once: (the command runs it, the command passes it on)."""
    # shortcut: a run behind another word (timeout, sudo, env, then, a flag that takes a value) is not seen, so its
    # record line has no call and the package is rejected; upgrade when real packages show such a form.
    path = r"""["']?(?:\./)?""" + re.escape(name) + r"(?![\w./-])"
    # shortcut: a write that stands in another statement or line than the `cat` or `<` (a group, a loop fed at its
    # end, a line continued after `|` or `\`) is not seen, so the package is rejected; upgrade when real packages show it.
    return (
        re.compile(r"[\s(]*(?:\w+=\S*\s+)*" + _RUNNER + path),
        re.compile(r"(?:(?<![\w./-])cat\s(?:[^<>;&|\n]*\s)?|<\s*)" + path),
    )


# A heredoc opener and its tag: 'TAG', "TAG", \TAG or a bare word of any characters the shell takes unquoted.
# The tag is read only when a blank, a shell operator or the line end follows it; `<<'E'OF` has no readable tag.
_OPENER = re.compile(
    r"""(?<!<)<<(?!<)(-?)[ \t]*(?:(?:(["'])([^"'\n]+)\2|\\?([^\s;&|<>()"'\\`$]+))(?![^ \t;&|<>()]))?"""
)


def _executed(command):
    """The command with every heredoc body that is not known to be executed blanked out (same length).

    Stored, so blanked: the opening line holds `cat` or `tee`, every file it writes is not a task record, and nothing
    after the heredoc in the same command runs that file. A heredoc fed to a shell or written to the record itself is
    kept. An opener that cannot be read (no readable tag, more text glued to the tag, no closing line, two openers on one line) blanks the rest
    of the command: its body is never counted as a write, so a record line it did write has no call and the package
    is rejected.
    """
    lines = command.split("\n")
    index = 0
    while index < len(lines):
        head = lines[index]
        openers = list(_OPENER.finditer(head))
        index += 1
        if not openers:
            continue
        tag = openers[0].group(3) or openers[0].group(4)
        strip = "\t" if openers[0].group(1) else ""
        end = next((at for at in range(index, len(lines)) if tag and lines[at].lstrip(strip) == tag), None)
        if len(openers) > 1 or end is None:
            lines[index:] = [" " * len(line) for line in lines[index:]]
            break
        targets = [_unquote(target) for target in _REDIRECT.findall(head)]
        targets += [_unquote(word) for tee in _TEE.finditer(head) for word in re.findall(_WORD, tee.group(1))]
        targets = [target for target in targets if not target.startswith("-")]
        rest = "\n".join(lines[end + 1:])
        if (
            re.search(r"(?<![\w./-])(?:cat|tee)(?![\w./-])", head) and targets
            and not any(target.endswith("progress.md") or _uses(rest, target) for target in targets)
        ):
            lines[index:end] = [" " * len(line) for line in lines[index:end]]
        index = end + 1
    return "\n".join(lines)


def _text(tool_input, key):
    value = tool_input.get(key)
    return value if isinstance(value, str) else ""


def _derive(tool, tool_input, cwd, named_files=""):
    """The derived values of one tool call: where and which record lines it writes, and whether it starts a client.

    `named_files` is the text of the files the session wrote earlier and this shell command uses (`_uses`); a write or a
    record line in it counts as if it stood in the command. A client start is looked for in the command only.
    """
    derived = {"record_path": None, "record_lines": [], "whole_file": False, "removes_lines": False, "starts_client": False}
    if tool == "Bash":
        command = _text(tool_input, "command")
        derived["starts_client"] = any(
            pattern.search(part) for part in _PART.split(command) for pattern in CLIENT_START_PATTERNS
        )
        command += named_files
        executed = _executed(command)
        write = _bash_write(executed)
        if write:
            position, target = write
            derived["record_path"] = _resolve(target, command[:position], cwd)
            derived["record_lines"] = record_lines(executed)
    elif tool in ("Edit", "Write") and _is_record(_text(tool_input, "file_path")):
        derived["record_path"] = _resolve(_text(tool_input, "file_path"), "", cwd)
        if tool == "Write":
            derived["whole_file"] = True
            derived["record_lines"] = record_lines(_text(tool_input, "content"))
        else:
            old = Counter(record_lines(_text(tool_input, "old_string")))
            for line in record_lines(_text(tool_input, "new_string")):
                if old[line] > 0:
                    old[line] -= 1
                else:
                    derived["record_lines"].append(line)
            derived["removes_lines"] = any(count > 0 for count in old.values())
    return derived


def _items(record, kind):
    message = record.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if not isinstance(content, list):
        return []
    return [item for item in content if isinstance(item, dict) and item.get("type") == kind]


def _raw_calls(path):
    """(call mapping, tool input) for every tool call of a file, in file order."""
    name = Path(path).name
    found = {}
    # path -> the Write and Edit calls on each other file this session wrote, as (call id, old text or None, new text);
    # kept in memory only and never returned. A call whose result is an error changed nothing and is skipped.
    written, refused = {}, set()

    def text_of(written_path):
        text = None
        for change_id, old, new in written[written_path]:
            if change_id in refused:
                continue
            text = new if old is None else text.replace(old, new) if text is not None else None
        return text

    for number, record in records(path):
        if record["type"] == "assistant":
            for item in _items(record, "tool_use"):
                call_id = item.get("id")
                if call_id in found:
                    continue
                stamp, reply_id = record.get("timestamp"), record["message"].get("id")
                if not all(isinstance(value, str) and value for value in (call_id, stamp, reply_id, item.get("name"))):
                    raise UsageError(f"{name}:{number}: tool call lacks an id, a name, a timestamp or a reply id")
                tool_input = item.get("input") if isinstance(item.get("input"), dict) else {}
                named_files = ""
                file_path = _text(tool_input, "file_path")
                if item["name"] == "Bash":
                    command = _text(tool_input, "command")
                    folder = record.get("cwd") + "/" if isinstance(record.get("cwd"), str) else None
                    # shortcut: a change refused after this shell call was read (same reply) still counts here;
                    # upgrade to deriving shell calls after all results if real files show that case.
                    named_files = "".join(
                        "\n" + (text_of(written_path) or "") for written_path in written
                        if _uses(command, written_path)
                        or (folder and written_path.startswith(folder) and _uses(command, written_path[len(folder):]))
                    )
                elif item["name"] == "Write" and file_path and not _is_record(file_path):
                    written.setdefault(file_path, []).append((call_id, None, _text(tool_input, "content")))
                elif item["name"] == "Edit" and file_path in written:
                    written[file_path].append((call_id, _text(tool_input, "old_string"), _text(tool_input, "new_string")))
                found[call_id] = ({
                    "ts": stamp, "reply_id": reply_id, "tool": item["name"], "tool_use_id": call_id, "file": name,
                    "result": "none", "helper_id": None, **_derive(item["name"], tool_input, record.get("cwd"), named_files),
                }, tool_input)
        elif record["type"] == "user":
            helper = record.get("toolUseResult")
            helper_id = helper.get("agentId") if isinstance(helper, dict) else None
            for item in _items(record, "tool_result"):
                if item.get("tool_use_id") in found:
                    call = found[item["tool_use_id"]][0]
                    call["result"] = "error" if item.get("is_error") is True else "ok"
                    if call["result"] == "error":
                        refused.add(item["tool_use_id"])
                    if isinstance(helper_id, str):
                        call["helper_id"] = helper_id
    return list(found.values())


def tool_calls(path):
    """The tool calls of a session file or helper file in file order, each joined to its result."""
    return [call for call, _ in _raw_calls(path)]


def _call_rank(call):
    """Which copy of one call to keep: one with a result, then one that found a record write, then more record lines."""
    return call["result"] != "none", call["record_path"] is not None, len(call["record_lines"])


def merge_calls(lists):
    """Join the call lists of several files; a tool call present in more than one file counts once."""
    merged = {}
    for calls in lists:
        for call in calls:
            kept = merged.get(call["tool_use_id"])
            # A copy from a file that lacks the earlier Write of a script found no record write; the copy of higher
            # rank is kept whatever the file order, and copies of equal rank keep the first.
            if kept is None or _call_rank(call) > _call_rank(kept):
                merged[call["tool_use_id"]] = call
    return list(merged.values())


# A helper start counts as a review when its name or description matches; only the boolean is kept.
REVIEW_PATTERN = re.compile(r"\breview", re.IGNORECASE)


class MissingHelper(Exception):
    """A start call names a helper id that has no helper file. The message names the id only."""


def seconds_between(first, last):
    """Seconds from one timestamp string to another."""
    return (datetime.fromisoformat(last.replace("Z", "+00:00")) - datetime.fromisoformat(first.replace("Z", "+00:00"))).total_seconds()


def helper_files(session_path):
    """Helper id to path, for every helper file under `<session>/subagents/` at any depth."""
    folder = Path(session_path).with_suffix("") / "subagents"
    return {path.stem[len("agent-"):]: path for path in sorted(folder.rglob("agent-*.jsonl"))}


def helper_links(path):
    """Helper id to its start call (ids, timestamp and whether it is a review), for one session or helper file."""
    links = {}
    for call, tool_input in _raw_calls(path):
        # The first start call wins: a later call that names the same helper continues it.
        if call["tool"] != "Agent" or call["helper_id"] is None or call["helper_id"] in links:
            continue
        links[call["helper_id"]] = {
            "tool_use_id": call["tool_use_id"], "reply_id": call["reply_id"], "ts": call["ts"],
            "is_review": _text(tool_input, "subagent_type").endswith("-reviewer")
            or any(REVIEW_PATTERN.search(_text(tool_input, key)) for key in ("name", "description")),
        }
    return links


def helper_calls(session_path):
    """One row per helper file of a session, nested helpers included: who started it, its models, sums and time."""
    files = helper_files(session_path)
    started = {}
    for parent, path in [(None, session_path), *files.items()]:
        for helper_id, link in helper_links(path).items():
            if helper_id not in files:
                raise MissingHelper(f"helper {helper_id} has no helper file")
            # The main session is read first, so a start call copied into a helper file keeps its first reader.
            if helper_id != parent:
                started.setdefault(helper_id, (parent, link))
    rows = []
    for helper_id, path in files.items():
        parent, link = started.get(helper_id, ("unlinked", None))
        own = replies(path)
        first = min((reply["first_ts"] for reply in own), default=None)
        last = max((reply["last_ts"] for reply in own), default=None)
        rows.append({
            "call_id": helper_id, "parent": parent, "start_reply_id": link["reply_id"] if link else None,
            "requested_model": ",".join(sorted({reply["requested_model"] for reply in own})),
            "served_model": ",".join(sorted({reply["served_model"] for reply in own})),
            **{name: sum(reply[name] for reply in own) for name in TOKEN_NAMES},
            "first_ts": first, "last_ts": last, "wall_s": seconds_between(first, last) if own else 0.0,
            "is_review": bool(link and link["is_review"]), "status": "ok" if own else "no_replies",
        })
    return rows


def as_usage_row(row):
    """One helper row under the field names of the issue 1674 usage row; stage, role and packet are the caller's."""
    return {
        "call_id": row["call_id"], "stage": "", "role": "", "packet": "",
        "requested_model": row["requested_model"], "served_model": row["served_model"],
        "input_tokens": row["tokens_in"], "cache_read_tokens": row["tokens_cache_read"],
        "cache_write_tokens": row["tokens_cache_write"], "output_tokens": row["tokens_out"],
        "first_ts": row["first_ts"], "last_ts": row["last_ts"], "status": row["status"],
    }
