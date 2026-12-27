"""Command line of the proof checks runner (issue 1672). A step with no code yet fails by name.
A check module `<name>.check` has `pool(repo, rule)`, `screen(case, box)`, `run(case, box)` and `controls(box)`."""

from __future__ import annotations

import argparse
import importlib
import sys
from pathlib import Path

import common

CHECKS = {name: f"{name}.check" for name in ("weaker_tests", "hook_replay", "fix_removed", "repro_first")}
COMMANDS = ("prepare", "pilot", "freeze", "run", "read", "score", "report")
VERIFIED = ("run", "read", "score", "report")


def main(argv: list[str] | None = None, root: Path = common.ROOT) -> int:
    parser = argparse.ArgumentParser(prog="proof.py")
    parser.add_argument("command", choices=COMMANDS)
    parser.add_argument("--check", required=True, choices=CHECKS)
    parser.add_argument("--round", type=int)
    args = parser.parse_args(argv)
    if args.round is None and args.command in ("freeze", *VERIFIED):
        parser.error(f"{args.command} needs --round")
    try:
        if args.command == "freeze":
            print(common.freeze(args.check, args.round, root))
            return 0
        if args.command in VERIFIED:
            # A plain file test: looking the module up would import its package before the verify.
            if not (root / args.check / "check.py").is_file():
                raise ValueError(f"no module {CHECKS[args.check]}")
            common.verify(args.check, args.round, root)
            sys.path.insert(0, str(root))
            importlib.import_module(CHECKS[args.check])
        raise ValueError(f"the {args.command} step for {args.check} is not written yet")
    except ValueError as err:
        print(f"proof.py: {err}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
