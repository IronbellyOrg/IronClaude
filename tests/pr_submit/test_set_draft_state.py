"""Tests for ``scripts/set-draft-state.sh`` (issue #375): read and set the PR draft state.

No test calls GitHub. A fake ``gh`` executable on ``PATH`` answers ``pr view``,
``pr ready``, the timeline call and ``repo view`` from files, and logs every call.
``FakeGh`` and the ``fake_gh`` fixture are importable by other test files (the
scenario tests use them).
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

import pytest

from tests.pr_submit.test_static_grep import _GH_CMD, _command_lines, _repo_scoped

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = (
    REPO_ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-pr-submit-protocol"
    / "scripts"
    / "set-draft-state.sh"
)

HEAD = "a" * 40
REPO = "acme/widgets"

FAKE_GH = r"""#!/usr/bin/env bash
dir="${FAKE_GH_DIR:?}"
printf '%s\n' "$*" >> "$dir/calls.log"
case "$1 $2" in
  "pr view")
    if [ -e "$dir/fail_view" ] || { [ -e "$dir/fail_verify_view" ] && [ -e "$dir/ready_done" ]; }; then
      cat "$dir/view_stderr" >&2 2>/dev/null
      exit 1
    fi
    cat "$dir/view.json" ;;
  "pr ready")
    left="$(cat "$dir/ready_failures" 2>/dev/null || echo 0)"
    if [ "$left" -gt 0 ]; then
      echo $((left - 1)) > "$dir/ready_failures"
      cat "$dir/ready_stderr" >&2 2>/dev/null
      exit 1
    fi
    if [ -e "$dir/fail_ready" ]; then
      cat "$dir/ready_stderr" >&2 2>/dev/null
      exit 1
    fi
    : > "$dir/ready_done"
    if [ ! -e "$dir/no_effect" ]; then
      if [ "${*: -1}" = "--undo" ]; then draft=true; else draft=false; fi
      jq --argjson d "$draft" '.isDraft = $d' "$dir/view.json" > "$dir/view.tmp" \
        && mv "$dir/view.tmp" "$dir/view.json"
      if [ -e "$dir/head_after_ready" ]; then
        jq --arg h "$(cat "$dir/head_after_ready")" '.headRefOid = $h' "$dir/view.json" > "$dir/view.tmp" \
          && mv "$dir/view.tmp" "$dir/view.json"
      fi
    fi ;;
  "pr create")
    case "$*" in
      *" --draft"*)
        jq '.isDraft = true' "$dir/view.json" > "$dir/view.tmp" && mv "$dir/view.tmp" "$dir/view.json" ;;
    esac
    echo "https://github.com/acme/widgets/pull/$(cat "$dir/created_number" 2>/dev/null || echo 7)" ;;
  "pr list") cat "$dir/list.json" 2>/dev/null || echo '[]' ;;
  "api --method") echo '{"id": 9001}' ;;
  "api --paginate")
    [ -e "$dir/fail_timeline" ] && exit 1
    n="$(cat "$dir/timeline_count" 2>/dev/null || echo 0)"
    i=0
    while [ "$i" -lt "$n" ]; do echo convert_to_draft; i=$((i + 1)); done ;;
  "repo view") echo upstream/parent ;;
  *) echo "unexpected gh call: $*" >&2; exit 1 ;;
esac
"""

_NEEDED_TOOLS = (
    "bash",
    "env",
    "jq",
    "wc",
    "tr",
    "sed",
    "git",
    "cat",
    "mv",
    "dirname",
    "mktemp",
    "rm",
)


@dataclass
class Run:
    returncode: int
    stdout: str
    stderr: str

    @property
    def json(self) -> dict:
        lines = self.stdout.splitlines()
        assert len(lines) == 1, self.stdout
        return json.loads(lines[0])


class FakeGh:
    """A fake ``gh`` on ``PATH`` whose answers live in files under ``dir``."""

    def __init__(self, root: Path) -> None:
        self.dir = root / "fake-gh"
        self.bin = root / "fake-bin"
        self.dir.mkdir()
        self.bin.mkdir()
        gh = self.bin / "gh"
        gh.write_text(FAKE_GH, encoding="utf-8")
        gh.chmod(0o755)
        self.configure()

    def configure(
        self,
        *,
        state: str = "OPEN",
        is_draft: bool = False,
        head: str = HEAD,
        auto_merge: bool = False,
        transitions: int = 0,
    ) -> None:
        view = {
            "state": state,
            "isDraft": is_draft,
            "headRefOid": head,
            "autoMergeRequest": {"enabledBy": "x"} if auto_merge else None,
        }
        (self.dir / "view.json").write_text(json.dumps(view), encoding="utf-8")
        (self.dir / "timeline_count").write_text(str(transitions), encoding="utf-8")

    def write(self, name: str, text: str) -> None:
        """Set one answer file of the fake (stderr text, queued failures, a head)."""
        (self.dir / name).write_text(text, encoding="utf-8")

    def fail_ready(self, stderr: str, times: int = 1) -> None:
        """Make the next ``times`` ``pr ready`` calls fail, printing ``stderr``."""
        self.write("ready_stderr", stderr)
        self.write("ready_failures", str(times))

    def gh(self, *args: str) -> Run:
        """Call the fake ``gh`` directly (the handlers the script itself never uses)."""
        env = {**os.environ, "FAKE_GH_DIR": str(self.dir)}
        result = subprocess.run(
            [str(self.bin / "gh"), *args],
            env=env,
            text=True,
            capture_output=True,
            timeout=30,
        )
        return Run(result.returncode, result.stdout, result.stderr)

    def flag(self, name: str, on: bool = True) -> None:
        path = self.dir / name
        if on:
            path.write_text("", encoding="utf-8")
        elif path.exists():
            path.unlink()

    def calls(self) -> list[str]:
        log = self.dir / "calls.log"
        return log.read_text(encoding="utf-8").splitlines() if log.exists() else []

    def is_draft(self) -> bool:
        return json.loads((self.dir / "view.json").read_text(encoding="utf-8"))[
            "isDraft"
        ]

    def run(self, *args: str, path: str | None = None) -> Run:
        env = {
            **os.environ,
            "PATH": path or f"{self.bin}{os.pathsep}{os.environ['PATH']}",
            "FAKE_GH_DIR": str(self.dir),
        }
        result = subprocess.run(
            [str(SCRIPT), *args],
            env=env,
            text=True,
            capture_output=True,
            timeout=30,
        )
        return Run(result.returncode, result.stdout, result.stderr)

    def restricted_path(self, root: Path, *, with_gh: bool, with_jq: bool) -> str:
        """A PATH holding only the tools the script needs, so one can be left out."""
        only = (
            root
            / ("path-gh" if with_gh else "path-nogh")
            / ("jq" if with_jq else "nojq")
        )
        only.mkdir(parents=True)
        for tool in _NEEDED_TOOLS:
            if tool == "jq" and not with_jq:
                continue
            found = shutil.which(tool)
            if found is None:
                pytest.skip(f"{tool} is not on PATH")
            (only / tool).symlink_to(found)
        if with_gh:
            (only / "gh").symlink_to(self.bin / "gh")
        return str(only)


@pytest.fixture
def fake_gh(tmp_path):
    for tool in ("bash", "jq"):
        if shutil.which(tool) is None:
            pytest.skip(f"{tool} is not on PATH")
    return FakeGh(tmp_path)


READ_FIELDS = {
    "ok",
    "state",
    "isDraft",
    "headRefOid",
    "autoMergeRequest",
    "transitions",
    "complete",
    "error",
    "error_class",
    "detail",
}
TO_FIELDS = {
    "ok",
    "state",
    "isDraft",
    "headRefOid",
    "changed",
    "error",
    "error_class",
    "detail",
    "head_matches",
}


# --- --read ------------------------------------------------------------------


def test_read_prints_one_json_line_with_every_field(fake_gh):
    fake_gh.configure(is_draft=False, transitions=3)
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--read")
    assert run.returncode == 0, run.stderr
    assert set(run.json) == READ_FIELDS
    assert run.json == {
        "ok": True,
        "state": "OPEN",
        "isDraft": False,
        "headRefOid": HEAD,
        "autoMergeRequest": False,
        "transitions": 3,
        "complete": True,
        "error": None,
        "error_class": None,
        "detail": None,
    }


def test_read_reports_an_armed_auto_merge(fake_gh):
    fake_gh.configure(auto_merge=True)
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--read")
    assert run.json["autoMergeRequest"] is True


def test_read_with_a_failing_timeline_call_is_incomplete(fake_gh):
    fake_gh.configure(transitions=4)
    fake_gh.flag("fail_timeline")
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--read")
    assert run.returncode == 0
    assert run.json["ok"] is True
    assert run.json["transitions"] is None
    assert run.json["complete"] is False


def test_read_with_a_failing_view_call_prints_ok_false_and_exits_1(fake_gh):
    fake_gh.flag("fail_view")
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--read")
    assert run.returncode == 1
    assert set(run.json) == READ_FIELDS
    assert run.json["ok"] is False
    assert run.json["error"] == "read_failed"
    assert run.json["transitions"] is None
    assert run.json["complete"] is False


# --- --to --------------------------------------------------------------------


def test_to_draft_on_a_draft_pr_makes_no_ready_call(fake_gh):
    fake_gh.configure(is_draft=True)
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    assert run.returncode == 0, run.stderr
    assert set(run.json) == TO_FIELDS
    assert run.json["ok"] is True
    assert run.json["changed"] is False
    assert run.json["isDraft"] is True
    assert not any(call.startswith("pr ready") for call in fake_gh.calls())


def test_to_ready_on_a_ready_pr_makes_no_ready_call(fake_gh):
    fake_gh.configure(is_draft=False)
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "ready")
    assert run.json["changed"] is False
    assert not any(call.startswith("pr ready") for call in fake_gh.calls())


def test_to_draft_changes_the_pr_with_undo_and_verifies(fake_gh):
    fake_gh.configure(is_draft=False)
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    assert run.returncode == 0, run.stderr
    assert run.json["ok"] is True
    assert run.json["changed"] is True
    assert run.json["isDraft"] is True
    assert run.json["error"] is None
    ready_calls = [c for c in fake_gh.calls() if c.startswith("pr ready")]
    assert len(ready_calls) == 1 and ready_calls[0].endswith("--undo")
    assert fake_gh.is_draft() is True


def test_to_ready_changes_the_pr_without_undo_and_verifies(fake_gh):
    fake_gh.configure(is_draft=True)
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "ready")
    assert run.returncode == 0, run.stderr
    assert run.json["changed"] is True
    assert run.json["isDraft"] is False
    ready_calls = [c for c in fake_gh.calls() if c.startswith("pr ready")]
    assert len(ready_calls) == 1 and "--undo" not in ready_calls[0]


@pytest.mark.parametrize("state", ["MERGED", "CLOSED"])
@pytest.mark.parametrize("target", ["draft", "ready"])
def test_to_on_a_pr_that_is_not_open_is_not_open(fake_gh, state, target):
    fake_gh.configure(state=state, is_draft=(target == "ready"))
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", target)
    assert run.returncode == 1
    assert run.json["ok"] is False
    assert run.json["error"] == "not_open"
    assert run.json["state"] == state
    assert run.json["changed"] is False
    assert not any(call.startswith("pr ready") for call in fake_gh.calls())


def test_a_mismatch_after_the_mutation_is_verify_failed(fake_gh):
    fake_gh.configure(is_draft=False)
    fake_gh.flag("no_effect")
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    assert run.returncode == 1
    assert run.json["ok"] is False
    assert run.json["error"] == "verify_failed"
    assert run.json["isDraft"] is False
    assert run.json["changed"] is False


def test_a_failing_ready_call_is_a_failed_mutation(fake_gh):
    fake_gh.configure(is_draft=False)
    fake_gh.flag("fail_ready")
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    assert run.returncode == 1
    assert run.json["ok"] is False
    assert run.json["error"] == "mutation_failed"


def test_to_with_a_failing_first_read_prints_ok_false_and_exits_1(fake_gh):
    fake_gh.flag("fail_view")
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "ready")
    assert run.returncode == 1
    assert set(run.json) == TO_FIELDS
    assert run.json["ok"] is False
    assert run.json["error"] == "read_failed"
    assert not any(call.startswith("pr ready") for call in fake_gh.calls())


def test_a_retry_after_a_landed_mutation_is_idempotent(fake_gh):
    """A second `--to draft` finds the PR already draft: `changed: false`, no call."""
    fake_gh.configure(is_draft=False)
    assert fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft").json["changed"]
    again = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    assert again.json["ok"] is True and again.json["changed"] is False
    assert len([c for c in fake_gh.calls() if c.startswith("pr ready")]) == 1


# --- error_class and detail ----------------------------------------------------

CLASS_SAMPLES = [
    ("gh: API rate limit exceeded for user ID 1.", "rate_limited"),
    ("GRAPHQL: SECONDARY RATE LIMIT hit", "rate_limited"),
    (
        "GraphQL: Resource not accessible by integration (updatePullRequest)",
        "permission",
    ),
    ("HTTP 403: Must have admin rights to Repository.", "permission"),
    ("must have write access to this repository", "permission"),
    ("HTTP 401: Bad credentials (https://api.github.com/graphql)", "auth"),
    ("gh: authentication required", "auth"),
    ("gh: Not Found (HTTP 404)", "not_found"),
    ("Could not resolve: 404", "not_found"),
    ("dial tcp: network is unreachable", "unknown"),
]


@pytest.mark.parametrize(("stderr", "expected"), CLASS_SAMPLES)
def test_a_failed_ready_call_is_classified_from_its_stderr(fake_gh, stderr, expected):
    fake_gh.configure(is_draft=False)
    fake_gh.fail_ready(stderr)
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    assert run.returncode == 1
    assert set(run.json) == TO_FIELDS
    assert run.json["ok"] is False
    assert run.json["error"] == "mutation_failed"
    assert run.json["error_class"] == expected
    assert run.json["detail"] and len(run.json["detail"]) <= 300
    assert run.json["detail"] == stderr


@pytest.mark.parametrize(("stderr", "expected"), CLASS_SAMPLES)
def test_a_failed_read_is_classified_from_its_stderr(fake_gh, stderr, expected):
    fake_gh.write("view_stderr", stderr)
    fake_gh.flag("fail_view")
    for args in (["--read"], ["--to", "ready"]):
        run = fake_gh.run("--pr", "7", "--repo", REPO, *args)
        assert run.returncode == 1
        assert run.json["error"] == "read_failed"
        assert run.json["error_class"] == expected
        assert run.json["detail"] == stderr


def test_a_failed_verify_read_keeps_its_stderr(fake_gh):
    fake_gh.configure(is_draft=False)
    fake_gh.flag("fail_verify_view")
    fake_gh.write("view_stderr", "HTTP 401: Bad credentials")
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    assert run.returncode == 1
    assert run.json["error"] == "verify_failed"
    assert run.json["error_class"] == "auth"
    assert run.json["detail"] == "HTTP 401: Bad credentials"


def test_a_failure_with_no_text_is_unknown_with_no_detail(fake_gh):
    fake_gh.configure(is_draft=False)
    fake_gh.flag("fail_ready")
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    assert run.json["error"] == "mutation_failed"
    assert run.json["error_class"] == "unknown"
    assert run.json["detail"] is None


def test_checks_that_print_nothing_are_unknown_without_detail(fake_gh):
    fake_gh.configure(state="MERGED", is_draft=False)
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    assert (run.json["error"], run.json["error_class"], run.json["detail"]) == (
        "not_open",
        "unknown",
        None,
    )
    fake_gh.configure(is_draft=False)
    fake_gh.flag("no_effect")
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    assert (run.json["error"], run.json["error_class"], run.json["detail"]) == (
        "verify_failed",
        "unknown",
        None,
    )


def test_a_success_has_a_null_error_class_and_detail(fake_gh):
    fake_gh.configure(is_draft=False, transitions=2)
    fake_gh.write("view_stderr", "a warning that must not leak")
    for args in (["--read"], ["--to", "draft"], ["--to", "draft"]):
        run = fake_gh.run("--pr", "7", "--repo", REPO, *args)
        assert run.returncode == 0, run.stderr
        assert run.json["ok"] is True
        assert run.json["error_class"] is None
        assert run.json["detail"] is None


def test_the_timeline_failure_alone_keeps_a_successful_read_clean(fake_gh):
    fake_gh.flag("fail_timeline")
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--read")
    assert run.json["ok"] is True
    assert (run.json["error_class"], run.json["detail"]) == (None, None)


def _detail_for(fake_gh, stderr):
    fake_gh.configure(is_draft=False)
    fake_gh.fail_ready(stderr)
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    assert run.returncode == 1
    return run.json["detail"]


def test_detail_is_null_for_empty_text_and_blank_text(fake_gh):
    assert _detail_for(fake_gh, "") is None
    assert _detail_for(fake_gh, "\n\t \r\n") is None


def test_detail_cut_is_exactly_300_characters(fake_gh):
    assert _detail_for(fake_gh, "x" * 299) == "x" * 299
    assert _detail_for(fake_gh, "x" * 300) == "x" * 300
    assert _detail_for(fake_gh, "x" * 301) == "x" * 300
    assert _detail_for(fake_gh, "y" * 5000) == "y" * 300


def test_detail_collapses_control_characters_and_stays_one_line(fake_gh):
    text = "gh: boom\nline two\r\n\tline three\x07\x1b[0m end"
    detail = _detail_for(fake_gh, text)
    assert detail == "gh: boom line two line three [0m end"
    assert not any(ord(c) < 32 or ord(c) == 127 for c in detail)


def test_detail_counts_characters_not_bytes_for_non_ascii_text(fake_gh):
    text = "échec: " + "日本語" * 150
    detail = _detail_for(fake_gh, text)
    assert detail == text[:300]
    assert len(detail) == 300


# --- queued failures, a failing verify read and a moving head ---------------------


def test_a_queued_ready_failure_clears_on_the_retry(fake_gh):
    fake_gh.configure(is_draft=True)
    fake_gh.fail_ready("API rate limit exceeded", times=1)
    first = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "ready")
    assert (first.json["ok"], first.json["error_class"]) == (False, "rate_limited")
    again = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "ready")
    assert again.returncode == 0, again.stderr
    assert (again.json["ok"], again.json["changed"]) == (True, True)
    assert len([c for c in fake_gh.calls() if c.startswith("pr ready")]) == 2


# --- --expect-head ------------------------------------------------------------------

OTHER = "b" * 40


def test_without_expect_head_head_matches_is_null_on_every_line(fake_gh):
    fake_gh.configure(is_draft=False)
    changed = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    unchanged = fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    assert changed.json["changed"] is True and changed.json["head_matches"] is None
    assert unchanged.json["changed"] is False and unchanged.json["head_matches"] is None


def test_expect_head_match_on_the_mutation_path(fake_gh):
    fake_gh.configure(is_draft=True)
    run = fake_gh.run(
        "--pr", "7", "--repo", REPO, "--to", "ready", "--expect-head", HEAD
    )
    assert run.returncode == 0, run.stderr
    assert (run.json["ok"], run.json["changed"], run.json["head_matches"]) == (
        True,
        True,
        True,
    )


def test_expect_head_mismatch_keeps_ok_true_on_the_mutation_path(fake_gh):
    fake_gh.configure(is_draft=True)
    run = fake_gh.run(
        "--pr", "7", "--repo", REPO, "--to", "ready", "--expect-head", OTHER
    )
    assert run.returncode == 0, run.stderr
    assert (run.json["ok"], run.json["changed"], run.json["head_matches"]) == (
        True,
        True,
        False,
    )
    assert run.json["error"] is None


def test_expect_head_compares_the_head_of_the_verify_read(fake_gh):
    """A push that lands between the first read and the verify read is not a match."""
    fake_gh.configure(is_draft=True)
    fake_gh.write("head_after_ready", OTHER)
    run = fake_gh.run(
        "--pr", "7", "--repo", REPO, "--to", "ready", "--expect-head", HEAD
    )
    assert run.returncode == 0, run.stderr
    assert run.json["headRefOid"] == OTHER
    assert (run.json["ok"], run.json["head_matches"]) == (True, False)


@pytest.mark.parametrize(("expect", "matches"), [(HEAD, True), (OTHER, False)])
def test_expect_head_on_the_short_circuit_path(fake_gh, expect, matches):
    fake_gh.configure(is_draft=True)
    run = fake_gh.run(
        "--pr", "7", "--repo", REPO, "--to", "draft", "--expect-head", expect
    )
    assert run.returncode == 0, run.stderr
    assert (run.json["ok"], run.json["changed"]) == (True, False)
    assert run.json["head_matches"] is matches
    assert not any(call.startswith("pr ready") for call in fake_gh.calls())


def test_expect_head_is_null_on_a_failure_line(fake_gh):
    fake_gh.configure(is_draft=True)
    fake_gh.flag("fail_ready")
    run = fake_gh.run(
        "--pr", "7", "--repo", REPO, "--to", "ready", "--expect-head", HEAD
    )
    assert run.json["error"] == "mutation_failed"
    assert run.json["head_matches"] is None


@pytest.mark.parametrize(
    "args",
    [
        ["--read", "--expect-head", HEAD],
        ["--expect-head", HEAD, "--read"],
        ["--to", "draft", "--expect-head"],
        ["--to", "draft", "--expect-head", ""],
    ],
)
def test_expect_head_usage_errors_exit_2(fake_gh, args):
    run = fake_gh.run("--pr", "7", "--repo", REPO, *args)
    assert run.returncode == 2, run.stderr
    assert run.stdout == ""
    assert fake_gh.calls() == []


# --- the fake handlers the other tests rely on --------------------------------------


def test_the_fake_gh_answers_create_list_and_comment_and_logs_each(fake_gh):
    fake_gh.configure(is_draft=False)
    fake_gh.write("created_number", "12")
    created = fake_gh.gh("pr", "create", "--repo", REPO, "--head", "feat", "--draft")
    assert created.stdout.strip() == "https://github.com/acme/widgets/pull/12"
    assert fake_gh.is_draft() is True
    listed = fake_gh.gh("pr", "list", "--repo", REPO, "--head", "feat")
    assert json.loads(listed.stdout) == []
    fake_gh.write("list.json", json.dumps([{"number": 12}]))
    listed = fake_gh.gh("pr", "list", "--repo", REPO, "--head", "feat")
    assert json.loads(listed.stdout) == [{"number": 12}]
    posted = fake_gh.gh(
        "api", "--method", "POST", f"repos/{REPO}/issues/12/comments", "-f", "body=x"
    )
    assert json.loads(posted.stdout) == {"id": 9001}
    calls = fake_gh.calls()
    assert [c.split()[0:2] for c in calls] == [
        ["pr", "create"],
        ["pr", "list"],
        ["pr", "list"],
        ["api", "--method"],
    ]


# --- exit codes --------------------------------------------------------------


@pytest.mark.parametrize(
    "args",
    [
        [],
        ["--read"],
        ["--pr", "x", "--read"],
        ["--pr", "-3", "--read"],
        ["--pr", "", "--read"],
        ["--pr"],
        ["--pr", "7", "--repo", REPO],
        ["--pr", "7", "--repo", REPO, "--read", "--bogus"],
        ["--pr", "7", "--repo", REPO, "--to", "label"],
        ["--pr", "7", "--repo", REPO, "--to"],
        ["--bogus"],
    ],
)
def test_usage_errors_exit_2_and_print_no_json(fake_gh, args):
    run = fake_gh.run(*args)
    assert run.returncode == 2, (args, run.stderr)
    assert run.stdout == ""
    assert run.stderr.startswith("set-draft-state:")
    assert fake_gh.calls() == []


def test_missing_gh_exits_127(fake_gh, tmp_path):
    path = fake_gh.restricted_path(tmp_path, with_gh=False, with_jq=True)
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--read", path=path)
    assert run.returncode == 127
    assert "gh CLI not found" in run.stderr
    assert run.stdout == ""


def test_missing_jq_exits_127(fake_gh, tmp_path):
    path = fake_gh.restricted_path(tmp_path, with_gh=True, with_jq=False)
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--read", path=path)
    assert run.returncode == 127
    assert "jq not found" in run.stderr
    assert run.stdout == ""
    assert fake_gh.calls() == []


def test_the_restricted_path_runs_the_script_when_both_tools_are_present(
    fake_gh, tmp_path
):
    path = fake_gh.restricted_path(tmp_path, with_gh=True, with_jq=True)
    run = fake_gh.run("--pr", "7", "--repo", REPO, "--read", path=path)
    assert run.returncode == 0, run.stderr
    assert run.json["ok"] is True


# --- repo scope --------------------------------------------------------------


def test_every_recorded_call_is_repo_scoped(fake_gh):
    fake_gh.configure(is_draft=False, transitions=2)
    fake_gh.run("--pr", "7", "--repo", REPO, "--read")
    fake_gh.run("--pr", "7", "--repo", REPO, "--to", "draft")
    fake_gh.run("--pr", "7", "--repo", REPO, "--to", "ready")
    calls = fake_gh.calls()
    assert calls, "the fake gh recorded no call"
    for call in calls:
        assert f"--repo {REPO}" in call or f"repos/{REPO}/" in call, call


def test_every_gh_line_of_the_script_is_repo_scoped():
    """The existing poll-script test covers only that script; this one is the proof
    for the new script: every gh command line carries --repo or a repos/ path."""
    pr_lines = []
    api_lines = []
    offenders = []
    for lineno, line in _command_lines(SCRIPT):
        if not _GH_CMD.search(line):
            continue
        if not _repo_scoped(line):
            offenders.append(f"{lineno}: {line.strip()}")
        if " pr " in line:
            pr_lines.append(line)
        if " api " in line:
            api_lines.append(line)
    assert not offenders, offenders
    assert pr_lines and api_lines


def test_the_script_is_executable_and_strict():
    text = SCRIPT.read_text(encoding="utf-8")
    assert text.startswith("#!/usr/bin/env bash\n")
    assert "\nset -euo pipefail\n" in text
    assert os.access(SCRIPT, os.X_OK)


def test_the_script_names_no_forbidden_operation():
    """It reads and flips the draft flag only: no push, force, stash or config."""
    text = SCRIPT.read_text(encoding="utf-8")
    for pattern in (
        r"\bgit\s+(push|stash|config|commit|checkout|reset)\b",
        r"--force\b",
        r"--no-verify\b",
        r"src/superclaude",
    ):
        assert re.search(pattern, text) is None, pattern
