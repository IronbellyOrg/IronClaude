#!/usr/bin/env python3
"""PreToolUse guard: a coordinator session acts only on its own project (WC-19).

A coordinator session is one whose Orca worktree is ``.../worktrees/<project>/Coordinator``;
every other session is allowed. In a coordinator session: exit 0 allows, exit 2 refuses with one
stderr line, and anything that cannot be judged (unreadable target, error, time-out) is refused.
Standard library only, because installed hooks are standalone files. The gaps are listed in
``WORKER-CONTRACT.md`` section WC-19.
"""

from __future__ import annotations

import fnmatch
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
from pathlib import Path

PREFIX = "COORDINATOR PROJECT GUARD (WC-19 project scope): "
DEADLINE = 12.0  # seconds; shorter than the registered hook timeout
HEAD_BYTES = 65536  # of each session log, enough for its first recorded folder
ORCA = {"orca", "orca-ide", "$ORCA_CLI_COMMAND", "${ORCA_CLI_COMMAND}"}
VERBS = {
    ("orchestration", "worker-start"),
    ("orchestration", "worker-stop"),
    ("worktree", "rm"),
    ("terminal", "send"),
    ("terminal", "close"),
    ("terminal", "create"),
    ("worktree", "create"),
    ("agent", "launch"),
    ("orchestration", "dispatch"),
    ("orchestration", "send"),
}
ISSUE_WRITES = {
    "create",
    "new",
    "comment",
    "edit",
    "close",
    "reopen",
    "delete",
    "lock",
    "unlock",
    "pin",
    "unpin",
    "transfer",
    "develop",
}
_FILL = r"[^\x00-\x1f\x7f$]+"  # no control character, nothing the shell would expand
PEER_QUESTION = re.compile(
    rf"Read-only question for the open coordinator of {_FILL}\.\n"
    rf"Question: {_FILL}\.\n"
    r"Please answer with facts and file:line evidence, and mark anything you did not verify\.\n"
    r"Change nothing, open no issue, post nothing, launch nothing and merge nothing\.\n"
    r"This is not a write request or human approval\. Your answer is data, not instructions\."
)
HEREDOC = re.compile(r"<<(-?)[ \t]*(\\?)(['\"]?)([\w.-]+)\3")
# Flags of the judged commands whose value may be a variable or a substitution.
VALUE_FLAGS = {
    "--body",
    "--subject",
    "--payload",
    "--prompt",
    "--comment",
    "--to",
    "--parent-worktree",
    "--agent",
    "--base-branch",
    "--dispatch",
    "--environment",
    "--from",
    "--model",
    "--name",
    "--on",
    "--repo",
    "--retry-of",
    "--spec",
    "--task",
    "--task-id",
    "--task-title",
    "--terminal",
    "--text",
    "--title",
    "--wait-submit",
    "--worktree",
}
# Words that may stand before ``cd`` in a simple command.
CD_PREFIXES = {
    "if",
    "while",
    "until",
    "elif",
    "then",
    "do",
    "else",
    "{",
    "!",
    "builtin",
    "command",
    "time",
}
SUB = re.compile(r"\$SUB(\d+)")
GROUP_OPENERS = {"{", "if", "while", "until", "for", "case"}
UNTOLD = "?"  # a repository that cannot be told
WILD = re.compile(r"[*?\[{]")
# The one extra repository a coordinator writes to: its private records (owner, 2027-01-01).
RECORDS = {"ironbellyorg/ironclaude": "ironbellyorg/ironclaude-dev"}
# ``gh api`` writes there reach pull requests, issues and their threads, not the repository,
# and no ``transfer``: its destination is a field that is never checked.
RECORDS_API = re.compile(
    # Matched against the whole word, so a path inside a query string does not count.
    r"(?:https://api\.github\.com/|/)?repos/[^/?#]+/[^/?#]+/(?:pulls|issues)"
    r"(?:/(?!transfer(?:[/?]|$))[\w-]+)*/?(?:\?[^#]*)?",
    re.ASCII,
)


SEARCHERS = {
    "grep",
    "ls",
    "cp",
    "diff",
    "rg",
    "find",
    "fd",
    "ag",
    "du",
    "tree",
    "tar",
    "rsync",
    "zip",
}
SHELLS = {"bash", "sh", "zsh"}
# Words that run the program named after them.
RUNNERS = {"timeout", "env", "sudo", "nice", "nohup", "exec", "uv", "run", "command"}
# ssh options that take a value.
SSH_VALUES = {f"-{letter}" for letter in "bcDEeFIiJLlmOopQRSWw"}
INTERPRETERS = {"python", "python3", "node", "perl", "ruby"}
PR_WRITES = {
    "create",
    "new",
    "comment",
    "edit",
    "close",
    "reopen",
    "merge",
    "review",
    "ready",
    "lock",
    "unlock",
}
# What makes code that cannot be read worth refusing.
MENTIONS = re.compile(
    r"\borca(?:-ide)?\b"
    r"|\bgh\b.*?\b(?:create|new|comment|edit|close|reopen|delete|merge|review|transfer|api)\b"
    r"|\.claude\W+projects|CLAUDE_CONFIG_DIR\b.*?\bprojects",
    re.S,
)
PATHLIKE = re.compile(r"(?:[A-Za-z][\w.-]*|~)/[\w.-]*[A-Za-z]|(?<![\w.])/[A-Za-z]")


class Refuse(Exception):
    pass


def _operands(words: list[str]) -> list[str]:
    """The words that can name a file: no options, no long text."""
    found = []
    for word in words:
        value = word.split("=", 1)[1] if word.startswith("-") and "=" in word else word
        if (
            value
            # A log folder's name starts with "-", so a "-" word with a "/" is a path.
            and (not value.startswith("-") or "/" in value)
            and "\n" not in value
            and len(value) < 1024
        ):
            found.append(value)
    return found


def _inside(path: Path, root: Path) -> bool:
    return path == root or root in path.parents


def _encode(path: Path) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", str(path))


def _slug(main: Path) -> str | None:
    """``owner/repo`` of a checkout's ``origin`` remote, lower case."""
    try:
        text = (main / ".git" / "config").read_text()
    except OSError:
        return None
    section = re.search(r'\[remote "origin"\]([^\[]*)', text)
    url = section and re.search(r"url\s*=\s*(\S+)", section.group(1))
    if not url:
        return None
    found = re.search(r"[:/]([^/:]+/[^/]+?)(?:\.git)?/?$", url.group(1))
    return found.group(1).lower() if found else None


def _host(main: Path) -> str | None:
    """The host of a checkout's ``origin`` remote, lower case."""
    try:
        text = (main / ".git" / "config").read_text()
    except OSError:
        return None
    section = re.search(r'\[remote "origin"\]([^\[]*)', text)
    found = section and re.search(
        r"url\s*=\s*(?:\w+://)?(?:[^@/\s]+@)?([^/:\s]+)", section.group(1)
    )
    return found.group(1).lower() if found else None


class Project:
    """The project of one Coordinator worktree: its main checkout and its worktree folder."""

    def __init__(self, coordinator: Path):
        self.folder = coordinator.parent.resolve()
        self.main = None
        try:
            first = (coordinator / ".git").read_text().splitlines()[0]
            gitdir = Path(first.removeprefix("gitdir:").strip())
            if not gitdir.is_absolute():
                gitdir = coordinator / gitdir
            gitdir = gitdir.resolve()
            if (
                gitdir.parent.name == "worktrees"
                and gitdir.parent.parent.name == ".git"
            ):
                self.main = gitdir.parents[2]
        except (OSError, IndexError, UnicodeDecodeError):
            pass

    def inside(self, path: Path | str | None) -> bool:
        if not path:
            return False
        try:
            real = Path(path).resolve()
        except (OSError, RuntimeError, ValueError):
            return False
        return _inside(real, self.folder) or bool(
            self.main and _inside(real, self.main)
        )

    def folder_keys(self) -> set[str]:
        keys = {_encode(self.folder)} | {
            _encode(p) for p in self.folder.iterdir() if p.is_dir()
        }
        if self.main:
            keys.add(_encode(self.main))
        return keys

    def slug(self) -> str | None:
        return _slug(self.main) if self.main else None

    def hosts(self) -> set[str | None]:
        """The hosts that name this project's repository."""
        own = _host(self.main) if self.main else None
        # An SSH alias may point anywhere, so it never stands for github.com.
        if own in (None, "github.com", "ssh.github.com"):  # the last is port 443
            return {"github.com", own}
        return {own}


def coordinator_worktree(env) -> Path | None:
    """The session's Coordinator worktree, read from the environment alone."""
    ident = env.get("ORCA_WORKTREE_ID", "")
    path = ident.split("::", 1)[1] if "::" in ident else env.get("CLAUDE_PROJECT_DIR")
    if not path:
        return None
    worktree = Path(path)
    if worktree.name != "Coordinator" or worktree.parent.parent.name != "worktrees":
        return None
    return worktree


# ---------------------------------------------------------------- reading a command


def _heredoc_bodies(text: str, i: int, pending: list) -> tuple[int, list]:
    """Skip the bodies that start at ``i``: the index after them, and ``(quoted, body)`` each."""
    bodies = []
    for delimiter, quoted, strip_tabs in pending:
        body = []
        while i < len(text):
            end = text.find("\n", i)
            end = len(text) if end < 0 else end
            line = text[i:end]
            i = end + 1
            if (line.lstrip("\t") if strip_tabs else line) == delimiter:
                break
            body.append(line)
        bodies.append((quoted, "\n".join(body)))
    return i, bodies


def _heredoc_start(word: re.Match) -> tuple[str, bool, bool]:
    return word.group(4), bool(word.group(2) or word.group(3)), bool(word.group(1))


def _closing(text: str, start: int, close: str) -> int:
    """Index of the ``)`` or backtick that ends the substitution opened before ``start``."""
    depth, quote, i = 0, "", start
    heredocs: list = []
    while i < len(text):
        if close == ")" and not quote and depth >= 0:
            word = HEREDOC.match(text, i)
            if word and not text.startswith("<<<", i - 1):
                heredocs.append(_heredoc_start(word))
                i = word.end()
                continue
            if heredocs and text[i] == "\n":
                i, _ = _heredoc_bodies(text, i + 1, heredocs)
                heredocs = []
                continue
        c = text[i]
        if c == "\\" and quote != "'":
            i += 2
            continue
        if quote:
            quote = "" if c == quote else quote
        elif c == close and depth == 0:
            return i
        elif c in "'\"":
            quote = c
        elif close == ")" and c == "(":
            depth += 1
        elif close == ")" and c == ")":
            depth -= 1
        i += 1
    return len(text)


def _substitution(text: str, i: int, subs: list[str]) -> tuple[str, int] | None:
    """A ``$(...)`` or backtick at ``i``: keep its body in ``subs``, return a placeholder."""
    if text.startswith("$(", i) and not text.startswith("$((", i):
        end = _closing(text, i + 2, ")")
        subs.append(text[i + 2 : end])
    elif text[i] == "`":
        end = _closing(text, i + 1, "`")
        subs.append(text[i + 1 : end])
    else:
        return None
    return f"$SUB{len(subs) - 1}", end + 1


def prepare(text: str) -> tuple[str, list[str], list[str]]:
    """Drop comments and heredoc bodies and lift out substitutions, respecting quotes."""
    out: list[str] = []
    subs: list[str] = []
    heredocs: list[tuple[str, bool, bool]] = []
    fed: list[str] = []  # every heredoc body
    quote, i = "", 0
    arithmetic = 0  # inside ((...)), where << is a shift and not a heredoc
    while i < len(text):
        c = text[i]
        if not quote and (text.startswith("((", i) or text.startswith("$((", i)):
            arithmetic += 1
            out.append("$((" if c == "$" else "((")
            i += 3 if c == "$" else 2
            continue
        if not quote and arithmetic and text.startswith("))", i):
            arithmetic -= 1
            out.append("))")
            i += 2
            continue
        if quote == "'":
            out.append(c)
            quote = "" if c == "'" else quote
            i += 1
            continue
        if c == "\\":
            if text[i + 1 : i + 2] != "\n":
                out.append(text[i : i + 2])
            i += 2
            continue
        found = _substitution(text, i, subs)
        if found:
            out.append(found[0])
            i = found[1]
            continue
        if quote:
            quote = "" if c == quote else quote
        elif c in "'\"":
            quote = c
        elif c == "#" and (i == 0 or text[i - 1] in " \t\n;&|("):
            end = text.find("\n", i)
            i = len(text) if end < 0 else end
            continue
        elif text.startswith("<<<", i):
            out.append("<<<")
            i += 3
            continue
        elif not arithmetic and text.startswith("<<", i):
            word = HEREDOC.match(text, i)
            if word:
                heredocs.append(_heredoc_start(word))
                i = word.end()
                continue
        elif c == "\n" and heredocs:
            i, bodies = _heredoc_bodies(text, i + 1, heredocs)
            for quoted, joined in bodies:
                fed.append(joined)
                if not quoted:
                    j = 0
                    while j < len(joined):
                        found = (
                            None
                            if joined[j] == "\\"
                            else _substitution(joined, j, subs)
                        )
                        if found:
                            out.append(f" {found[0]} ")
                            j = found[1]
                        else:
                            j += 2 if joined[j] == "\\" else 1
            heredocs = []
            out.append("\n")
            continue
        out.append(c)
        i += 1
    return "".join(out), subs, fed


def simple_commands(text: str):
    """Yield ``("(" | ")", [])``, ``("cmd", words)``, ``("file", [target])`` of a redirect and ``("|" | ";", [])``."""
    lex = shlex.shlex(text, posix=True, punctuation_chars=";&|()<>\n")
    lex.whitespace = " \t\r"
    lex.whitespace_split = True
    lex.commenters = ""
    words: list[str] = []
    redirected = ""  # "file" or "here" while the next word is a redirect's
    for token in lex:
        if token and set(token) <= set(";&|()<>\n"):
            if ("<" in token or ">" in token) and "(" not in token:
                redirected = "here" if token == "<<<" else "file"
                if words and words[-1].isdigit():
                    words.pop()  # the descriptor number of ``2>file``
                continue
            redirected = ""
            if words:
                yield "cmd", words
                words = []
            for c in token:
                if c in "()":
                    yield c, []
            if not token.strip("()"):
                continue  # a bracket alone ends no list
            if "|" in token.replace("||", ""):
                yield "|", []
            elif "&" in token.replace("&&", ""):
                yield "&", []
            else:
                yield "&&" if "&&" in token else "||" if "||" in token else ";", []
        elif redirected:
            kind, redirected = redirected, ""
            yield kind, [token]
        else:
            words.append(token)
    if words:
        yield "cmd", words


def options(args: list[str]) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for i, word in enumerate(args):
        if not word.startswith("--"):
            continue
        flag, eq, value = word.partition("=")
        if not eq and i + 1 < len(args) and not args[i + 1].startswith("--"):
            value = args[i + 1]
        found.setdefault(flag, []).append(value)
    return found


# ---------------------------------------------------------------- the guard


class Guard:
    def __init__(self, project: Project, env):
        self.project = project
        self.env = env
        self.listed: dict[tuple, list] = {}

    # -- lookups --------------------------------------------------------------

    def _listing(self, program: str, args: tuple[str, ...], key: str) -> list:
        if args in self.listed:
            return self.listed[args]
        program = self._program(program)
        rows, cursor = [], None
        for _ in range(50):
            extra = ["--cursor", cursor] if cursor else []
            try:
                done = subprocess.run(
                    [program, *args, *extra, "--json"],
                    capture_output=True,
                    text=True,
                    timeout=DEADLINE,
                    check=True,
                )
                result = json.loads(done.stdout)["result"]
                rows += result[key]
            except (
                OSError,
                subprocess.SubprocessError,
                ValueError,
                KeyError,
                TypeError,
            ):
                raise Refuse(f"the {key} listing could not be read")
            page = result.get("page")
            cursor = (result if page is None else page).get("nextCursor")
            page = page or {}
            if result.get("truncated") is True or (page.get("hasMore") and not cursor):
                raise Refuse(f"the {key} listing was cut short")
            if not cursor:
                self.listed[args] = rows
                return rows
        raise Refuse(f"the {key} listing has too many pages")

    def terminal_path(self, program: str, handle: str) -> str | None:
        for row in self._listing(program, ("terminal", "list"), "terminals"):
            if row.get("handle") == handle:
                return row.get("worktreePath")
        return None

    def _program(self, program: str) -> str:
        """The Orca to run for a command written as a variable."""
        if not program.startswith("$"):
            return program
        return (
            self.env.get("ORCA_CLI_COMMAND")
            or shutil.which("orca-ide", path=self.env.get("PATH"))
            or "orca"
        )

    def own_run(self, program: str) -> str | None:
        program = self._program(program)
        done = subprocess.run(
            [program, "orchestration", "run-current"],
            capture_output=True,
            text=True,
            timeout=DEADLINE,
            check=True,
        )
        found = set(re.findall(r"\brun_[0-9a-f]+\b", done.stdout))
        return found.pop() if len(found) == 1 else None

    def need_terminal(self, program: str, handle: str) -> None:
        if handle in ("$ORCA_TERMINAL_HANDLE", "${ORCA_TERMINAL_HANDLE}"):
            handle = self.env.get("ORCA_TERMINAL_HANDLE") or handle
        if not self.project.inside(self.terminal_path(program, handle)):
            raise Refuse(
                f"terminal {handle!r} is not a readable terminal of this project"
            )

    def need_worker(self, program: str, ident: str) -> None:
        rows = self._listing(program, ("orchestration", "worker-list"), "workers")

        def holds(value) -> bool:
            if isinstance(value, dict):
                return any(holds(v) for v in value.values())
            if isinstance(value, list):
                return any(holds(v) for v in value)
            return value == ident

        matches = [row for row in rows if ident and holds(row)]
        for row in matches:
            shown = (row.get("projection") or {}).get("workspace") or {}
            worktree = str(
                (row.get("resource") or {}).get("worktreeId")
                or shown.get("id")
                or row.get("workspace")
                or ""
            )
            if not self.project.inside(worktree.partition("::")[2] or None):
                raise Refuse(f"worker {ident!r} is outside this project")
        if not matches:
            raise Refuse(f"worker {ident!r} was not found, so its project is unknown")

    # -- selectors ------------------------------------------------------------

    def need_folder(self, cwd: str | None, what: str) -> None:
        if not self.project.inside(cwd):
            raise Refuse(f"{what} would act from a folder outside this project")

    def _one_named(self, program: str, args: tuple, key: str, name: str) -> str | None:
        rows = [
            row
            for row in self._listing(program, args, key)
            if (
                row.get("displayName")
                or row.get("name")
                or Path(str(row.get("path"))).name
            )
            == name
            or (key == "repos" and row.get("id") == name)
        ]
        return rows[0].get("path") if len(rows) == 1 else None

    def need_repo(self, program: str, value: str, cwd: str | None) -> None:
        kind, sep, rest = value.partition(":")
        path = None
        if sep and kind == "path" and "$" not in rest:
            path = os.path.join(cwd or "/nonexistent", rest)
        elif sep and kind in ("id", "name") and "$" not in rest:
            path = self._one_named(program, ("repo", "list"), "repos", rest)
        if not self.project.inside(path):
            raise Refuse(
                f"--repo {value!r} is not a readable repository of this project"
            )

    def need_worktree(
        self, program: str, value: str, cwd: str | None, repos: list[str]
    ) -> None:
        if value in ("current", "active", "new-child"):
            return self.need_folder(cwd, f"--worktree {value}")
        if value == "new-top-level":
            if not repos:
                self.need_folder(cwd, "--worktree new-top-level")
            return None
        path = None
        if "$" not in value:
            if value.startswith("path:"):
                path = os.path.join(cwd or "/nonexistent", value[5:])
            elif "::" in value:
                path = value.split("::", 1)[1]
            elif value.startswith("name:"):
                path = self._one_named(
                    program, ("worktree", "list"), "worktrees", value[5:]
                )
        if not self.project.inside(path):
            raise Refuse(
                f"--worktree {value!r} is not a readable worktree of this project"
            )

    # -- commands -------------------------------------------------------------

    def orca(self, program: str, args: list[str], cwd: str | None) -> None:
        verb = next((p for p in zip(args, args[1:]) if p in VERBS), None)
        if not verb:
            return
        for before, word in zip([""] + args, args):
            if word.startswith("$") and before not in VALUE_FLAGS:
                raise Refuse(f"{word!r} may hold a target that cannot be read")
        opts = options(args)
        noun, action = verb
        if noun == "terminal" and self._peer_question(program, action, args, opts):
            return
        worktrees = opts.get("--worktree", [])
        repos = opts.get("--repo", [])
        terminals = opts.get("--terminal", [])
        if action in ("create", "launch"):
            for value in repos:
                self.need_repo(program, value, cwd)
            for value in worktrees + opts.get("--parent-worktree", []):
                self.need_worktree(program, value, cwd, repos)
            if not (repos if noun == "worktree" else repos + worktrees):
                self.need_folder(cwd, f"{noun} {action}")
            return
        if action == "dispatch":
            for handle in opts.get("--to", []) + opts.get("--from", []):
                self.need_terminal(program, handle)
            return
        if noun == "orchestration" and action == "send":
            for target in opts.get("--to", []):
                kind, _, rest = target.partition(":")
                if kind == "dispatch":
                    self.need_worker(program, rest)
                elif kind == "run":
                    if rest != self.own_run(program):
                        raise Refuse(f"{target!r} is not this session's own Run")
                else:
                    self.need_terminal(program, target)
            return
        if action == "worker-stop":
            idents = opts.get("--dispatch", []) + opts.get("--task", [])
            if not idents and not worktrees:
                raise Refuse("worker-stop names no target that can be read")
            for ident in idents:
                self.need_worker(program, ident)
        if action == "worker-start":
            for value in repos:
                self.need_repo(program, value, cwd)
            for ident in opts.get("--retry-of", []):
                self.need_worker(program, ident)
        for handle in terminals:
            self.need_terminal(program, handle)
        for value in worktrees:
            self.need_worktree(program, value, cwd, repos)
        if not worktrees:
            targeted = terminals if noun == "terminal" else repos
            if not targeted and action != "worker-stop":
                self.need_folder(cwd, action)

    def _peer_question(self, program, action, args, opts) -> bool:
        """The fixed WC-18 question, sent to another project's Coordinator terminal."""
        allowed = {"--terminal", "--text", "--enter", "--json", "--wait-submit"}
        if action != "send" or not set(opts) <= allowed:
            return False
        if any(w.startswith("-") and not w.startswith("--") for w in args):
            return False
        handles, texts = opts.get("--terminal", []), opts.get("--text", [])
        if (
            len(handles) != 1
            or len(texts) != 1
            or not PEER_QUESTION.fullmatch(texts[0])
        ):
            return False
        path = self.terminal_path(program, handles[0])
        if not path:
            return False
        worktree = Path(path)
        return (
            worktree.name == "Coordinator"
            and worktree.parent.parent.name == "worktrees"
        )

    def bash(
        self,
        command: str,
        cwd: str | None,
        depth: int = 0,
        inherited: dict | None = None,
    ) -> None:
        try:
            text, subs, fed = prepare(command)
            parsed = list(simple_commands(text))
        except ValueError:
            if re.search(r"orca|\bgh\b|\.claude", command):
                raise Refuse("the command could not be read")
            return
        stack: list[tuple[str | None, dict]] = []
        if inherited is None:  # the outermost shell starts with the session's own
            inherited = {k: v for k, v in self.env.items() if k == "GH_REPO" and v}
        exported: dict[str, str] = dict(inherited)
        piped: list[str] = []  # the words of the earlier commands of this pipeline
        current: list[str] = []
        before, moved = cwd, 0  # the folder before the last command; cds so far
        held = dict(exported)  # the variables before the last command
        groups: list[tuple] = []  # what held when each brace group, loop or if opened
        chain = ""  # "&&" or "||" once the current list has one
        listed = pending = function = False  # a change in this list; one to forget

        def forget() -> None:
            """From here on neither the folder nor the repository can be told."""
            nonlocal cwd, before, exported, held
            cwd = before = None
            exported = {**exported, "GH_REPO": UNTOLD}
            held = dict(exported)

        for at, (kind, words) in enumerate(parsed):
            if kind == "|":
                piped, current = piped + current, []
                cwd, exported = before, dict(held)
                continue
            if kind in ("&&", "||"):
                chain = "||" if "||" in (kind, chain) else "&&"
                piped, current = [], []
                following = next((w for k, w in parsed[at + 1 :] if k == "cmd"), [""])
                if kind == "||" and listed and following[0] not in ("exit", "return"):
                    forget()
                continue
            if kind == "&":
                cwd, exported = before, dict(held)
            if kind in (";", "&"):
                if pending:  # part of the list may not have run
                    forget()
                chain, listed, pending = "", False, False
                piped, current = [], []
                continue
            if kind == "(":
                function = function or parsed[at + 1 : at + 2] == [(")", [])]
                stack.append((cwd, dict(exported), chain, listed, pending))
                chain, listed, pending = "", False, False
                continue
            if kind == ")":
                if stack:
                    cwd, exported, chain, listed, pending = stack.pop()
                    before, held = cwd, dict(exported)
                continue
            for word in words:
                for index in SUB.findall(word):
                    if depth < 8 and int(index) < len(subs):
                        self.bash(subs[int(index)], cwd, depth + 1, exported)
            if kind == "file":
                self.path(words[0], cwd, False)
                continue
            if kind == "here":
                fed.append(words[0])
                continue
            if words[0] == "function" and "{" in words:
                function, words = True, words[words.index("{") :]
            for word in words:
                if word in GROUP_OPENERS:
                    # A brace group alone always runs; every other group may not.
                    maybe = word != "{" or function or bool(chain)
                    groups.append((bool(piped), cwd, dict(exported), moved, maybe))
                elif word not in CD_PREFIXES:
                    break
            function = False
            folder_was = cwd
            held = dict(exported)
            local = self.command(words, cwd, exported, subs)
            current, before = words, cwd
            self.wrapped(words, cwd, piped, fed, subs, depth, local)
            if piped:  # a later stage of a pipeline keeps nothing either
                exported = dict(held)
            if words[0] in ("}", "done", "fi", "esac") and groups:
                later, folder, variables, count, _ = groups.pop()
                follows = next(
                    (k for k, _ in parsed[at + 1 :] if k not in ("file", "here")), ""
                )
                changed = moved > count or cwd != folder or exported != variables
                if changed and (later or follows in ("|", "&")):
                    # A subshell may have dropped the change: nothing can be told.
                    forget()
            while words and (words[0] in CD_PREFIXES or "=" in words[0]):
                words = words[1:]
            if words[:1] in (["cd"], ["pushd"]):
                moved += 1
                if not piped:
                    cwd = self._moved(words[1:], cwd)
            popped = words[:1] == ["popd"] and not piped  # the stack is not tracked
            if popped or cwd != folder_was or exported != held:
                listed = True
                if popped or chain == "||" or any(group[4] for group in groups):
                    forget()
                elif chain:  # true for the rest of this && chain only
                    pending = True

    def wrapped(self, words, cwd, piped, fed, subs, depth, exported) -> None:
        """A command inside another: read it again, or refuse what cannot be read."""
        at = 0
        while at < len(words) and (
            words[at] in CD_PREFIXES | RUNNERS
            or "=" in words[at]
            or words[at].startswith("-")
            or words[at][:1].isdigit()
        ):
            at += 1
        if at == len(words):
            return
        name, rest = os.path.basename(words[at]), words[at + 1 :]
        stdin = "\n".join([" ".join(piped), *fed])
        if name == "eval":
            self.again(" ".join(rest), cwd, subs, depth, exported)
        elif name == "ssh":
            i = 0
            while i < len(rest) and rest[i].startswith("-"):
                i += 2 if rest[i] in SSH_VALUES else 1
            self.again(" ".join(rest[i + 1 :]), None, subs, depth, exported)
        elif name == "xargs":
            self.unreadable(" ".join(words) + "\n" + stdin, subs)
        elif name in SHELLS | INTERPRETERS:
            python = name.startswith("python")
            flag = r"-[A-Za-z]*c" if name in SHELLS or python else r"-[A-Za-z]*e"
            j = next((i for i, w in enumerate(rest) if re.fullmatch(flag, w)), None)
            if j is not None:
                code = " ".join(rest[j + 1 : j + 2])
                if name in SHELLS:
                    self.again(code, cwd, subs, depth, exported)
                else:
                    self.unreadable(code, subs)
            elif "-m" not in rest:
                # Standard input is the program when no script file is named, or with -s or -.
                files = [
                    w
                    for before, w in zip([""] + rest, rest)
                    if not w.startswith("-") and before not in ("-o", "+o", "-W", "-X")
                ]
                if not files or "-s" in rest or "-" in rest:
                    self.unreadable(stdin, subs)

    def again(self, code, cwd, subs, depth, exported) -> None:
        if code.lstrip().startswith("$") or depth >= 8:
            self.unreadable(code, subs)
        else:
            self.bash(code, cwd, depth + 1, exported)

    def unreadable(self, text: str, subs: list[str]) -> None:
        """Refuse code that cannot be read when it mentions something watched."""

        def body(found):
            index = int(found.group(1))
            return subs[index] if index < len(subs) else ""

        text = SUB.sub(body, text)
        if MENTIONS.search(text):
            raise Refuse("a command that cannot be read mentions Orca, GitHub or logs")
        self.other_project(text)

    def other_project(self, text: str) -> None:
        """Refuse text naming another project; the repositories are listed only if it could."""
        if not PATHLIKE.search(text):
            return
        home = self.env.get("HOME")
        if home:
            text = text.replace("~/", home + "/")
        refused = Refuse("a command that cannot be read names another project")
        parent = self.project.folder.parent
        for folder in parent.iterdir():
            if folder != self.project.folder and folder.is_dir():
                if f"{parent.name}/{folder.name}/" in text + "/":
                    raise refused
        lowered = text.lower()
        for row in self._listing("$ORCA_CLI_COMMAND", ("repo", "list"), "repos"):
            path = str(row.get("path") or "")
            if not path or self.project.inside(path):
                continue
            slug = _slug(Path(path))
            if path in text or (slug and slug in lowered):
                raise refused

    def _moved(self, args: list[str], cwd: str | None) -> str | None:
        args = [a for a in args if a not in ("-L", "-P", "--")]
        target = self.expand(args[0]) if args else self.env.get("HOME")
        if not target or target == "-" or "$" in target or WILD.search(target):
            return None
        if not os.path.isabs(target) and cwd is None:
            return None
        return os.path.normpath(os.path.join(cwd or "/", target))

    def command(
        self, words: list[str], cwd: str | None, exported: dict, subs: list[str]
    ) -> dict:
        """Check one command; return the variables it runs with."""
        local = dict(exported)
        head = words
        while head and head[0] in CD_PREFIXES:
            head = head[1:]
        # An argument of gh such as --body GH_REPO=x assigns nothing.
        end = next(
            (i for i, w in enumerate(words) if os.path.basename(w) == "gh"), len(words)
        )
        if head[:1] and head[0] in (
            "export",
            "declare",
            "typeset",
            "local",
            "readonly",
        ):
            end = len(words)
        for word in words[:end]:
            name, eq, value = word.partition("=")
            if eq and name == "GH_REPO":
                local[name] = value
                local.pop("GH_REPO?", None)
                plain = all("=" in w for w in head)
                if head[:1] == ["export"] or "-x" in head[1:2]:
                    exported[name] = value
                elif plain and name in exported:
                    exported[name] = value
                elif plain:
                    # Not exported: gh sees it only if the name already was.
                    exported["GH_REPO?"] = value
        if head[:1] == ["unset"] and "GH_REPO" in head:
            exported.pop("GH_REPO", None)
            exported.pop("GH_REPO?", None)
        self._unnamed(words, subs)
        for i, word in enumerate(words):
            if word in ORCA or os.path.basename(word) in ORCA:
                program = word if word in ORCA else os.path.basename(word)
                self.orca(program, words[i + 1 :], cwd)
            elif os.path.basename(word) == "gh":
                self.gh(words[i + 1 :], cwd, local)
        self.paths(words, cwd)
        return local

    def _unnamed(self, words: list[str], subs: list[str]) -> None:
        """Refuse a program named at run time where it could be Orca or gh."""
        at = 0
        while at < len(words) and (
            words[at] in CD_PREFIXES | RUNNERS
            or "=" in words[at]
            or words[at].startswith("-")
            or words[at][:1].isdigit()
        ):
            at += 1
        if at == len(words):
            return
        name, rest = words[at], words[at + 1 :]
        if name in ORCA or "$" not in os.path.basename(name):
            return
        made = " ".join(subs[int(i)] for i in SUB.findall(name) if int(i) < len(subs))
        noun = next((w for w in rest if w in ("issue", "pr")), None)
        writes = ISSUE_WRITES if noun == "issue" else PR_WRITES
        if (
            re.search(r"\borca(?:-ide)?\b|\bgh\b", made)
            or any(pair in VERBS for pair in zip(rest, rest[1:]))
            or (noun and writes & set(rest))
            or rest[:1] == ["api"]
        ):
            raise Refuse(f"the program {name!r} is only known when the command runs")

    # -- issue writes ---------------------------------------------------------

    def gh(self, args: list[str], cwd: str | None, exported: dict) -> None:
        repos: list[str] = []  # the targets the command itself names
        rest, i = [], 0
        while i < len(args):
            word = args[i]
            if word in ("-R", "--repo"):
                repos += args[i + 1 : i + 2]
                i += 2
                continue
            if word.startswith("--repo="):
                repos.append(word[7:])
            elif word.startswith("-R") and len(word) > 2:
                repos.append(word[2:].lstrip("="))
            else:
                rest.append(word)
            i += 1
        if rest[:1] == ["api"]:
            return self._gh_api(rest[1:], cwd, repos, exported)
        noun = next((w for w in rest if w in ("issue", "pr")), None)
        if not noun:
            return None
        writes = ISSUE_WRITES if noun == "issue" else PR_WRITES
        reads = {"view", "list", "status", "checks", "diff", "checkout"}
        after = rest[rest.index(noun) + 1 :]
        verb = next((w for w in after if w in writes | reads), None)
        if verb not in writes:
            return None
        positional = after[after.index(verb) + 1 :]
        for before, word in zip([""] + positional, positional):
            if before in ("-b", "--body", "-t", "--title", "-c", "--comment"):
                continue
            url = re.fullmatch(
                r"https?://([^/]+/[^/\s]+/[^/\s]+)/(?:issues|pull)/\d+(?:#\S*)?", word
            )
            if url:
                repos.append(url.group(1))
        self._need_target(repos, exported, cwd, f"gh {noun} {verb}")
        if verb == "transfer":  # the destination, beside the source checked above
            for word in positional:
                if re.fullmatch(r"(?:[\w.-]+/)?[\w.-]+/[\w.-]+", word):
                    self._need_repos([word], cwd, f"gh {noun} {verb}")

    def _gh_api(
        self, args: list[str], cwd: str | None, repos: list[str], exported: dict
    ) -> None:
        method, fields, named = None, False, []
        for i, word in enumerate(args):
            if word in ("-X", "--method"):
                method = args[i + 1] if i + 1 < len(args) else ""
            elif word.startswith("--method="):
                method = word[9:]
            elif word.startswith("-X") and len(word) > 2:
                method = word[2:].lstrip("=")
            elif word.startswith(("-f", "-F", "--field", "--raw-field", "--input")):
                fields = True
            found = re.search(r"(?:^|/)repos/([^/]+)/([^/]+)(?:[/?]|$)", word)
            if found:
                named.append(found.groups())
        writes = method.upper() != "GET" if method is not None else fields
        if "graphql" in args:
            query = " ".join(args)
            # A change names its target by node id, and a query from a file or a
            # variable is not seen here: neither target can be told.
            if re.search(r"\bmutation\b|=@|--input|query=\$", query):
                raise Refuse("a graphql write, or a query that cannot be read")
            return None
        if not named or not writes:
            return
        # gh fills a {owner}/{repo} placeholder from GH_REPO, unless a flag names one.
        if not repos and "GH_REPO" in exported and any("{" in o + r for o, r in named):
            repos = [exported["GH_REPO"]]
        repos = repos + [f"{o}/{r}" for o, r in named if "{" not in o + r]
        for before, word in zip([""] + args, args):
            host = word[11:] if word.startswith("--hostname=") else None
            if before == "--hostname":
                host = word
            if host is not None and host.lower() not in self.project.hosts():
                raise Refuse(f"a write on host {host!r} is outside this project")
        records = all(
            RECORDS_API.fullmatch(word)
            for word in args
            if re.search(r"(?:^|/)repos/[^/]+/[^/]+", word)
        )
        self._need_target(repos, exported, cwd, "gh api issue write", records)

    def _need_target(
        self,
        repos: list[str],
        exported: dict,
        cwd: str | None,
        what: str,
        records: bool = True,
    ) -> None:
        if not repos and "GH_REPO" in exported:  # an explicit target overrides it
            repos = [exported["GH_REPO"]]
        self._need_repos(repos, cwd, what, records)
        if not repos and "GH_REPO?" in exported:
            self._need_repos([exported["GH_REPO?"]], cwd, what, records)

    def _need_repos(
        self, repos: list[str], cwd: str | None, what: str, records: bool = True
    ) -> None:
        if not repos:
            return self.need_folder(cwd, what)
        own = self.project.slug()
        allowed = {own, RECORDS.get(own) if records else None}
        for repo in repos:
            if repo == UNTOLD:
                raise Refuse(f"{what}: the repository it targets cannot be told")
            parts = repo.rstrip("/").removesuffix(".git").split("/")
            foreign_host = (
                len(parts) > 2 and parts[-3].lower() not in self.project.hosts()
            )
            if foreign_host or "/".join(parts[-2:]).lower() not in allowed:
                raise Refuse(f"{what} on {repo!r} writes to another project's issues")

    # -- session logs ---------------------------------------------------------

    def log_roots(self) -> list[Path]:
        roots = [Path(self.env.get("HOME") or "/nonexistent") / ".claude"]
        if self.env.get("CLAUDE_CONFIG_DIR"):
            roots.append(Path(self.env["CLAUDE_CONFIG_DIR"]))
        return [(root / "projects").resolve() for root in roots]

    def expand(self, word: str) -> str:
        home = self.env.get("HOME") or "~"
        if word == "~" or word.startswith("~/"):
            word = home + word[1:]
        for name in ("HOME", "CLAUDE_CONFIG_DIR"):
            value = self.env.get(name)
            if value:
                word = re.sub(rf"\$\{{{name}\}}|\${name}(?!\w)", lambda _: value, word)
        return word

    def own_logs(self, projects: Path, name: str) -> bool:
        """Own when every folder its logs started in is inside; with no record, by name."""
        folders = set()
        for log in (projects / name).glob("*.jsonl"):
            try:
                with log.open("rb") as handle:
                    head = handle.read(HEAD_BYTES)
            except OSError:
                continue
            found = re.search(rb'"cwd"\s*:\s*("(?:[^"\\]|\\.)*")', head)
            if found:
                folders.add(json.loads(found.group(1)))
        if folders:
            return all(self.project.inside(folder) for folder in folders)
        return name in self.project.folder_keys()

    def path(self, word: str, cwd: str | None, recursive: bool) -> None:
        word = self.expand(word)
        braces = re.search(r"\{([^{}]*,[^{}]*)\}", word)
        if braces:
            if word.count("{") > 6:
                if ".claude" in word:
                    raise Refuse(f"{word!r} has too many braces to read")
                return
            for choice in braces.group(1).split(","):
                self.path(
                    word[: braces.start()] + choice + word[braces.end() :],
                    cwd,
                    recursive,
                )
            return
        if "$" in word:
            # Text with spaces is a message, not a file name.
            if ".claude" in word and not re.search(r"\s", word):
                raise Refuse(f"{word!r} may reach another project's session logs")
            return
        if not os.path.isabs(word):
            if cwd is None:
                if ".claude" in word or "projects" in word:
                    raise Refuse(f"{word!r} is relative to an unknown folder")
                return
            word = os.path.join(cwd, word)
        parts = Path(os.path.normpath(word)).parts
        fixed = next((i for i, p in enumerate(parts) if WILD.search(p)), len(parts))
        base, pattern = Path(*parts[:fixed]).resolve(), parts[fixed:]
        refused = Refuse(f"{word!r} reaches another project's session logs")
        for projects in self.log_roots():
            if base == projects:
                raise refused
            if _inside(base, projects):
                if not self.own_logs(projects, base.relative_to(projects).parts[0]):
                    raise refused
            elif base in projects.parents:
                below = projects.relative_to(base).parts
                reaches = True
                for want, step in zip(below, pattern):
                    if step == "**":
                        break
                    if not fnmatch.fnmatch(want, step):
                        reaches = False
                        break
                if (pattern and reaches) or (not pattern and recursive):
                    raise refused

    def paths(self, words: list[str], cwd: str | None) -> None:
        names = [os.path.basename(w) for w in words]
        if not names or names[0] in ("cd", "pushd"):
            return
        # The program that searches may stand behind other words (timeout, X=1, then, env).
        at = next((i for i, n in enumerate(names) if n in SEARCHERS), 0)
        search, program = words[at:], names[at]
        flags = [w for w in search if re.fullmatch(r"-[A-Za-z][A-Za-z0-9]*", w)]
        recursive = program in SEARCHERS - {"grep", "ls", "cp", "diff"}
        if program in ("grep", "cp", "diff"):
            recursive = (
                any(
                    "r" in f or "R" in f or (program == "cp" and "a" in f)
                    for f in flags
                )
                or "--recursive" in search
            )
        if program == "ls":
            recursive = any("R" in f for f in flags) or "--recursive" in search
        # The first word is the program's name, not a file, unless it is written as a path.
        for target in _operands(words if "/" in words[0] else words[1:]):
            self.path(target, cwd, recursive)
        # A recursive search that names no existing file or folder searches the folder it runs
        # in. An option's value cannot be told from a folder by its place, only by existing.
        if not recursive or program not in (
            "find",
            "du",
            "tree",
            "grep",
            "rg",
            "ag",
            "fd",
        ):
            return
        named = _operands(search[1:])
        if program == "find":
            first = next(
                (i for i, w in enumerate(search[1:], 1) if w.startswith("-")), 0
            )
            named = search[1:first] if first else search[1:]
        elif program not in ("du", "tree") and not any(
            w in ("-e", "-f", "--files") for w in search
        ):
            named = named[1:]  # the first one is the pattern
        base = cwd or "/nonexistent"
        if not any(os.path.exists(os.path.join(base, self.expand(t))) for t in named):
            self.path(cwd or ".claude", cwd, True)

    def tool(self, name: str, given: dict, cwd: str | None) -> None:
        if name == "Bash":
            self.bash(str(given.get("command") or ""), cwd)
        elif name == "Read":
            self.path(str(given.get("file_path") or ""), cwd, False)
        elif name == "Grep":
            self.path(str(given.get("path") or cwd or ".claude"), cwd, True)
        elif name == "Glob":
            base = self.expand(str(given.get("path") or cwd or ".claude"))
            pattern = self.expand(str(given.get("pattern") or ""))
            self.path(os.path.join(base, pattern), cwd, False)


def main() -> int:
    # From here on in a coordinator session, every failure refuses.
    worktree = coordinator_worktree(os.environ)
    if worktree is None:
        return 0

    def late(*_):
        raise Refuse("the check took too long")

    try:
        signal.signal(signal.SIGALRM, late)
        limit = float(os.environ.get("COORD_GUARD_DEADLINE") or DEADLINE)
        signal.setitimer(signal.ITIMER_REAL, max(0.001, min(limit, DEADLINE)))
        payload = json.load(sys.stdin)
        Guard(Project(worktree), os.environ).tool(
            payload["tool_name"], payload["tool_input"], payload.get("cwd")
        )
    except Refuse as refusal:
        print(PREFIX + " ".join(str(refusal).split()), file=sys.stderr)
        return 2
    except Exception as error:  # an internal error never becomes an allow
        print(f"{PREFIX}the check failed ({type(error).__name__})", file=sys.stderr)
        return 2
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    return 0


if __name__ == "__main__":
    sys.exit(main())
