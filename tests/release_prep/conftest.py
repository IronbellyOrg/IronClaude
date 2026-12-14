"""Shared stubs for the tests of scripts/release_prep.py.

The script runs git and gh only through ``_run``; these tests replace ``_run`` (and the
working-tree reader ``_read``) with a fake world, so no real git or gh runs and no file
is written outside pytest's temporary folder.
"""

import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "release_prep.py"

_spec = importlib.util.spec_from_file_location("release_prep", SCRIPT)
rp = importlib.util.module_from_spec(_spec)
sys.modules["release_prep"] = rp
_spec.loader.exec_module(rp)

DEV, STG, REL = "dev-branch", "stg-branch", "rel-branch"
SHA = "a" * 40

CHANGELOG_PREP_OPEN = "# Changelog\n\n## [Unreleased]\n\n### New\n- an entry\n\n## [6.1.0] - 2026-11-01\n- old\n"


class World:
    """A fake checkout, origin and GitHub. Every field is a plain dict or value."""

    def __init__(self):
        self.calls: list[list[str]] = []
        self.roles = {"development": DEV, "staging": STG, "release": REL}
        self.origin = "https://github.com/IronbellyOrg/IronClaude"
        self.tag_text: str | None = (
            "a\trefs/tags/v6.1.0\nb\trefs/tags/v6.0.0\nc\trefs/tags/v3.9\n"
        )
        self.prs: list[dict] = []
        self.gh_fails = False
        self.head = "work-branch"
        self.merged_back = True
        self.has_dev_tip = True
        self.status = ""
        self.working = {
            "pyproject.toml": 'version = "6.1.0"\n',
            "CHANGELOG.md": CHANGELOG_PREP_OPEN,
        }
        self.at_ref = {
            f"origin/{DEV}": {"CHANGELOG.md": CHANGELOG_PREP_OPEN},
            "HEAD": {
                "pyproject.toml": 'version = "6.1.0"\n',
                "CHANGELOG.md": CHANGELOG_PREP_OPEN,
            },
        }

    def run(self, argv):
        self.calls.append(list(argv))
        verb = argv[1]
        if argv[0] == "gh":
            if self.gh_fails:
                return 1, ""
            if argv[2] == "view":
                number = int(argv[argv.index("--repo") + 2])
                row = next((p for p in self.prs if p["number"] == number), None)
                return (0, json.dumps(row)) if row else (1, "")
            state = argv[argv.index("--state") + 1] if "--state" in argv else "all"
            rows = [
                p for p in self.prs if state == "all" or p["state"].lower() == state
            ]
            return 0, json.dumps(rows)
        if verb == "config":
            return (
                (0, self.roles[argv[-1].split(".")[-1]] + "\n")
                if self.roles
                else (1, "")
            )
        if verb == "remote":
            return 0, self.origin + "\n"
        if verb == "ls-remote":
            return (0, self.tag_text) if self.tag_text is not None else (1, "")
        if verb == "rev-parse":
            return 0, self.head + "\n"
        if verb == "merge-base":
            return (
                (0, "")
                if (self.has_dev_tip if argv[-1] == "HEAD" else self.merged_back)
                else (1, "")
            )
        if verb == "show":
            ref, _, path = argv[2].partition(":")
            files = self.at_ref.get(ref, {})
            return (0, files[path]) if path in files else (1, "")
        if verb == "status":
            return 0, self.status
        return 0, ""

    def pr(self, number, version, state):
        row = {
            "number": number,
            "title": f"chore(release): prepare {version}",
            "state": state,
            "mergeCommit": {"oid": SHA} if state == "MERGED" else None,
            "baseRefName": DEV,
        }
        self.prs.append(row)
        return row


@pytest.fixture
def world(monkeypatch):
    w = World()
    monkeypatch.setattr(rp, "_run", w.run)
    monkeypatch.setattr(rp, "_read", lambda path: w.working.get(path))
    return w


@pytest.fixture
def call(world, capsys):
    """Run main(argv); return (exit code, last output line, all output)."""

    def go(*argv):
        code = rp.main(list(argv))
        out = capsys.readouterr().out
        return code, out.strip().splitlines()[-1], out

    return go
