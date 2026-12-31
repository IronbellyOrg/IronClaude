"""PreToolUse hook of a reviewed run: the only thing that lets a Bash call through.

The runner copies this file to `<run>/bin/guard.py`, which is read-only while the review runs. It answers
"allow" for a few exact meanings, however they are spelled, and "deny" for everything else: without an
answer Claude Code would still run `ls`, `cat`, `echo` and other read-only commands on its own. An allowed
call is replaced by the words that were checked, each quoted, so the shell expands nothing not seen here.

It runs on its own: standard library only.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import sys
from pathlib import Path

# more than one command, a redirect, a substitution, or anything the shell would expand itself
FORBIDDEN = re.compile(r"[;|&<>`\n\r\\*?\[\]{}()]|\$(?!HOME(?![A-Za-z0-9_]))")
SCORER = "home/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py"
UV_FLAGS = ("--no-project", "--no-sync", "--offline", "-I")
# what the two reviewed commands call; the rest starts runs, runs git or writes files of its own
REVIEW = ("cluster", "ledger", "manifest", "merge", "panel", "verify-citations")
LISTS = (
    "--files",
    "--old-files",
    "--new-files",
)  # the paths inside such a list are not checked
WRITES = ("--out", "--ledger", "--kept", "--report-draft")
# the options the reviewed instructions give `review identity`, each with its value in the next word
IDENTITY = {
    "record": (
        "--out",
        "--run-id",
        "--step",
        "--round",
        "--reviewer-id",
        "--agent-id",
        "--requested",
        "--replaced-panel",
        "--resolution",
        "--failure-reason",
    ),
    "check": ("--out", "--run-id", "--agent-id", "--failed", "--contract"),
}
REPEATED = ("--agent-id", "--failed")  # by `check` alone
# these two have no other form
EXACT = (
    ["review", "check-launch", "--launch-role", "reflect-reviewer"],
    ["review", "identity", "check", "--help"],
)
REFUSED = (
    "Refused. Send one command at a time, each in its own call, with no `;`, `|`, redirect or substitution: "
    "`superclaude review "
    "cluster|ledger|manifest|merge|panel|verify-citations` writing under the report folder, "
    "`superclaude review identity record|check`, "
    "`superclaude review check-launch --launch-role reflect-reviewer`, `test`, "
    "`sha256sum <file>`, the REPORT.md rename, or the scoring script. One joined call is allowed: "
    "`identity check ... --contract <report folder>/return-contract.yaml && ` the REPORT.md rename or "
    "its `manifest advance --stage published`."
)


def rewrite(command: str, cwd: str, root: Path) -> str | None:
    """The command to run instead, or None when this hook gives no answer."""
    home = f"{root}/home"

    def real(word: str, base: str) -> Path:
        return Path(os.path.realpath(os.path.join(base, word)))

    def inside(path: Path, folder: Path = root) -> bool:
        return path == folder or folder in path.parents

    def contained(args: list[str], base: str) -> bool:
        """Every argument that looks like a path stays in the run."""
        values = [a.partition("=")[2] if a.startswith("-") else a for a in args]
        return all(inside(real(v, base)) for v in values if "/" in v or v == "..")

    report = root / "report"

    def options(
        args: list[str], names: tuple[str, ...], repeated: tuple[str, ...] = ()
    ) -> dict | None:
        """``args`` as options of ``names``, each with its value; None for anything else."""
        given: dict[str, list[str]] = {}
        rest = iter(args)
        for option in rest:
            value = next(rest, "")
            if option not in names or not value.strip() or value.startswith("-"):
                return None
            if option in given and option not in repeated:
                return None
            given.setdefault(option, []).append(value)
        return given

    def identity(args: list[str], base: str) -> bool:
        """`review identity record|check` as the reviewed instructions write it."""
        sub, rest = "".join(args[2:3]), args[3:]
        if sub not in IDENTITY:
            return False
        if sub == "record" and rest.count("--reask") == 1:
            rest = [a for a in rest if a != "--reask"]
        given = options(rest, IDENTITY[sub], REPEATED if sub == "check" else ())
        if given is None or "--out" not in given:
            return False
        out = real(given["--out"][0], base)
        # a file the call reads is the one the instructions name
        return inside(out, report) and all(
            real(value, base) == path
            for option, path in (
                ("--resolution", out / "panel/resolution.json"),
                ("--contract", report / "return-contract.yaml"),
            )
            for value in given.get(option, [])
        )

    def one(words: list[str], cwd: str) -> list[str] | None:
        """The words to run for one command, or None."""
        if not words:
            return None
        program, *args = words
        found = (
            str(real(program, cwd))
            if "/" in program
            else os.path.realpath(shutil.which(program) or "")
        )

        def named(name: str) -> bool:
            return program == name or found == os.path.realpath(
                shutil.which(name) or "-"
            )

        run: list[str] | None = None
        if found == str(root / "bin/superclaude"):
            if args in EXACT or (
                args[:2] == ["review", "identity"] and identity(args, cwd)
            ):
                run = [found, *args]
            elif (
                args[:1] == ["review"]
                and args[1:]
                and args[1] in REVIEW
                # named panel commands only, and no `--`, which would hide one from this check
                and (args[1] != "panel" or args[2:3] in (["resolve"], ["validate"]))
                and "--" not in args
                and all(a.strip() for a in args)
            ):
                run = [found, *args]
                for i, arg in enumerate(args):
                    option, equals, value = arg.partition("=")
                    if option in LISTS or (
                        arg.startswith("-") and not arg.startswith("--")
                    ):
                        return None
                    # a panel template of the session's own would name its seats: packaged names only
                    if option == "--template" and not (
                        value if equals else "".join(args[i + 1 : i + 2])
                    ).startswith("@"):
                        return None
                    if option in WRITES:
                        value = value if equals else "".join(args[i + 1 : i + 2])
                        if not inside(real(value, cwd), report):
                            return None
        elif named("test"):
            if contained(args, cwd):
                run = ["test", *args]
        elif named("sha256sum"):
            # no option at all: `--check` would read whatever its list names
            if args and all(
                not a.startswith("-")
                and inside(real(a, cwd))
                and real(a, cwd).is_file()
                for a in args
            ):
                run = ["sha256sum", *args]
        elif named("mv"):
            if [str(real(a, cwd)) for a in args] == [
                str(report / "REPORT.md.draft"),
                str(report / "REPORT.md"),
            ]:
                run = ["mv", str(report / "REPORT.md.draft"), str(report / "REPORT.md")]
        else:
            rest = list(args)
            if program == "uv" and rest[:1] == ["run"]:
                rest = rest[1:]
                while rest and rest[0] in UV_FLAGS:
                    rest = rest[1:]
                interpreter, rest = (rest[0], rest[1:]) if rest else ("", [])
            else:
                interpreter = program
            while rest and rest[0] == "-I":
                rest = rest[1:]
            script = root / SCORER
            if (
                interpreter in ("python", "python3")
                and rest
                and real(rest[0], cwd) == script
                and contained(rest[1:], cwd)
            ):
                # this interpreter, so no project, `.venv` or config file of the folder is read
                run = [sys.executable, "-I", "-B", str(script), *rest[1:]]
        return run

    def publishes(check: list[str], publish: list[str]) -> bool:
        """The two publish calls: the identity check, then only when it passes the report."""
        superclaude = str(root / "bin/superclaude")
        if check[:4] != [superclaude, "review", "identity", "check"]:
            return False
        if "--contract" not in check:
            return False
        if real(check[check.index("--out") + 1], cwd) != report:
            return False
        if publish[0] == "mv":
            return True
        given = options(publish[4:], ("--out", "--stage", "--report-draft"))
        return (
            publish[:4] == [superclaude, "review", "manifest", "advance"]
            and given is not None
            and list(given) == ["--out", "--stage", "--report-draft"]
            and real(given["--out"][0], cwd) == report
            and given["--stage"] == ["published"]
            and real(given["--report-draft"][0], cwd) == report / "REPORT.md.draft"
        )

    parts = command.split(" && ")
    if len(parts) > 2 or any(FORBIDDEN.search(part) for part in parts):
        return None
    words = []
    for part in parts:
        split = []
        for word in shlex.split(part):
            word = word.replace("$HOME", home)
            if word == "~" or word.startswith("~/"):
                word = home + word[1:]
            split.append(word)
        words.append(split)
    if len(words) == 2 and words[0][:1] != ["cd"]:
        check, publish = one(words[0], cwd), one(words[1], cwd)
        if not (check and publish and publishes(check, publish)):
            return None
        return f"{shlex.join(check)} && {shlex.join(publish)}"
    prefix = ""
    if len(words) == 2:
        change, words = words[0], words[1:]
        # `..` through a link means one folder to the shell and another to realpath
        if len(change) != 2 or change[0] != "cd" or ".." in Path(change[1]).parts:
            return None
        target = real(change[1], cwd)
        # only the run's top folder or the report folder: nothing is written beside installed files
        if (
            not (target == root or inside(target, root / "report"))
            or not target.is_dir()
        ):
            return None
        # the instructions change no folder before these
        if words[0][1:3] in (["review", "identity"], ["review", "check-launch"]):
            return None
        cwd = str(target)
        prefix = f"cd {shlex.quote(cwd)} && "
    run = one(words[0], cwd)
    return None if run is None else prefix + shlex.join(run)


def main() -> None:
    try:
        event = json.load(sys.stdin)
        root = Path(__file__).resolve().parents[1]
        tool_input = event["tool_input"]
        command = tool_input["command"]
    except Exception:  # exit 2 blocks the call
        sys.exit(2)
    try:
        command = rewrite(command, event.get("cwd") or str(root), root)
    except Exception:
        command = None
    answer = {"hookEventName": "PreToolUse"}
    if command is None:
        answer.update(permissionDecision="deny", permissionDecisionReason=REFUSED)
    else:
        answer.update(
            permissionDecision="allow",
            permissionDecisionReason="a call the review needs",
            updatedInput={**tool_input, "command": command},
        )
    json.dump({"hookSpecificOutput": answer}, sys.stdout)


if __name__ == "__main__":
    main()
