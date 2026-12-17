"""Shared fixtures for the iteration-plan tests: the fake `gh` transport, the recorded-fixture loader and the team sample.

The fake transport is the only transport any test in this folder uses by default: `lib.gh.default_transport` is replaced
for every test, so a test that forgets to pass a transport still never reaches GitHub.
"""

import copy
import json
import sys
from pathlib import Path

import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
FIXTURES = Path(__file__).parent / "fixtures"
sys.path.insert(0, str(SKILL / "scripts"))
from lib import config, gh  # noqa: E402


class FakeGh:
    """A scripted `gh`: rules map a substring (or a predicate) of the joined arguments to a list of results."""

    def __init__(self):
        self.calls: list[list[str]] = []
        self.rules: list[list] = []  # [matcher, [responses], index]

    def on(self, matcher, *responses):
        """Answer calls whose joined arguments contain `matcher` (or for which matcher(args) is true), in order; the last repeats."""
        self.rules.append([matcher, list(responses), 0])
        return self

    def run(self, args):
        self.calls.append(list(args))
        text = " ".join(args)
        for rule in self.rules:
            matcher, responses, i = rule
            hit = matcher(args) if callable(matcher) else matcher in text
            if hit:
                rule[2] = min(i + 1, len(responses) - 1)
                resp = responses[i]
                if isinstance(resp, Exception):
                    raise resp
                return resp
        return gh.Result(1, "", f"fake gh: no rule for: {text}")

    def write_calls(self) -> list[list[str]]:
        """Calls that look like a write: a method flag, an input flag, a field flag outside graphql, a mutation query, a `gh project`
        subcommand that is not a read (`item-add`, `item-edit` ... : four of the eight write kinds are made that way), or a `gh issue` /
        `gh pr` subcommand other than `list` and `view`."""
        out = []
        for c in self.calls:
            text = " ".join(c)
            if (
                any(f in c for f in ("-X", "--method", "--input"))
                or "mutation" in text.lower()
            ):
                out.append(c)
            elif (
                c[:1] == ["project"]
                and c[1:2] not in (["view"], ["field-list"], ["item-list"])
            ) or (c[:1] in (["issue"], ["pr"]) and c[1:2] not in (["list"], ["view"])):
                out.append(c)
            elif (
                c[:1] == ["api"]
                and "graphql" not in c
                and any(a in ("-f", "-F", "--field", "--raw-field") for a in c)
            ):
                out.append(c)
        return out


def ok(text: str) -> "gh.Result":
    return gh.Result(0, text, "")


def fail(err: str = "boom", rc: int = 1) -> "gh.Result":
    return gh.Result(rc, "", err)


@pytest.fixture
def fake_gh():
    return FakeGh()


@pytest.fixture(autouse=True)
def _fake_is_the_default_transport(monkeypatch):
    """Every Gh built without a transport gets an empty fake that answers every call with a failure."""
    default = FakeGh()
    monkeypatch.setattr(gh, "default_transport", lambda: default)
    monkeypatch.setattr(
        gh.SubprocessTransport,
        "run",
        lambda self, args: (_ for _ in ()).throw(
            AssertionError("a test reached the real gh")
        ),
    )
    return default


# The fixtures below are used by several test modules. Each is registered here once: a fixture that several test
# modules import is registered under every one of them, and `pytest --fixtures` (a CI step) cannot sort two such
# registrations that have the same key. The test modules that need another `world` define their own.
@pytest.fixture
def world(request):
    """The apply tests' world (their `build_world`); a test file with its own `world` fixture overrides it."""
    from .test_apply import build_world

    return build_world(getattr(request, "param", {}))


@pytest.fixture
def live_box(world, tmp_path, monkeypatch, capsys):
    from .test_ongoing_live import build_live_box

    return build_live_box(world, tmp_path, monkeypatch, capsys)


@pytest.fixture
def planned(world, live_box, capsys, monkeypatch):
    from .test_apply import make_planned

    return make_planned(world, live_box, capsys, monkeypatch)


@pytest.fixture
def team_config():
    """The validated sample team (design section 6), a fresh copy per test."""
    raw = json.loads((FIXTURES / "team-sample.json").read_text())
    return config.validate(copy.deepcopy(raw))


@pytest.fixture
def recorded():
    """Load a recorded, scrubbed fixture from fixtures/recorded/<name>.json; it must carry a provenance line."""

    def load(name):
        data = json.loads((FIXTURES / "recorded" / f"{name}.json").read_text())
        assert data.get("_provenance"), f"{name}.json has no provenance line"
        return data

    return load
