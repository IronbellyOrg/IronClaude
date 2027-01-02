"""Tests for scripts/unattended_report.py, the helper of /sc:implement --unattended.

This file covers the subcommands ``parse`` (the executable argument grammar),
``check-dir`` (the report-directory check), ``gate`` (the stoprule panel report check)
and the ``write`` core (the ledger read and the atomic contract write), plus the
script's own hygiene (stdlib imports only, no git or gh call).
"""

from __future__ import annotations

import ast
import errno
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

_REPO = Path(__file__).resolve().parents[2]
_REL = "skills/sc-implement-protocol/scripts/unattended_report.py"
_SCRIPT = _REPO / "src/superclaude" / _REL
_spec = importlib.util.spec_from_file_location("unattended_report_t", _SCRIPT)
ur = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ur)

WC4 = (
    "unattended mode needs exactly one report directory: --report-dir <dir>, "
    "or this command's own directory output flag"
)
FLAGS = "--report-dir, --plan-review and --plan-only need --unattended"
WAIVE = "--waive-plan-review needs --unattended"


def run_parse(capsys, raw: str):
    code = ur.main(["parse", "--", raw])
    return code, json.loads(capsys.readouterr().out)


@pytest.fixture()
def plan(tmp_path, monkeypatch):
    """An existing plan file; the working directory is its folder."""
    p = tmp_path / "plan.md"
    p.write_text("# plan\n", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    return str(p)


# --- parse -----------------------------------------------------------------------
def test_flags_first_with_a_path(capsys, plan):
    code, out = run_parse(
        capsys, f"--unattended --report-dir .dev/r --plan-review rep.md {plan}"
    )
    assert code == 0 and "refusal" not in out
    assert out["unattended"] is True
    assert out["report_dir"] == ".dev/r" and out["report_dir_count"] == 1
    assert out["plan_review"] == "rep.md"
    assert out["plan_only"] is False and out["waive_plan_review"] is False
    assert out["source"] == [plan] and out["rest"] == []


def test_flag_after_one_existing_file(capsys, plan):
    code, out = run_parse(
        capsys, f"{plan} --unattended --resume --report-dir .dev/r --plan-review r.md"
    )
    assert code == 0
    assert out["unattended"] is True and out["report_dir"] == ".dev/r"
    assert out["source"] == [plan] and out["rest"] == ["--resume"]


def test_flag_after_text_or_missing_file_does_not_count(capsys, plan):
    for raw in (
        "fix the bug --unattended",
        "nofile.md --unattended",
        f"{plan} extra --unattended",
        f"{plan} --unattended extra",
    ):
        code, out = run_parse(capsys, raw)
        assert code == 0 and out["unattended"] is False, raw


def test_unattended_inside_quotes_is_ignored(capsys, plan):
    for raw in (
        f'"--unattended" {plan}',
        f"'--unattended' {plan}",
        'fix "--unattended" thing',
        f'"run with --unattended now" {plan}',
    ):
        code, out = run_parse(capsys, raw)
        assert code == 0 and out["unattended"] is False and "refusal" not in out, raw
    # an ignored quoted switch leaves --report-dir without a switch: refused
    code, out = run_parse(capsys, f'--report-dir d "--unattended" {plan}')
    assert code == 2 and out["refusal"] == FLAGS and out["stop_code"] is None


@pytest.mark.parametrize(
    "flag", ["--report-dir .dev/r", "--plan-review rep.md", "--plan-only"]
)
def test_three_flags_without_unattended_are_refused(capsys, plan, flag):
    for raw in (f"{flag} {plan}", f"{plan} {flag}"):
        code, out = run_parse(capsys, raw)
        assert code == 2, raw
        assert out["refusal"] == FLAGS and out["stop_code"] is None
        assert out["unattended"] is False


def test_report_dir_duplicate_and_missing_use_the_exact_wc4_text(capsys, plan):
    for raw in (
        f"--unattended {plan}",
        f"--unattended --report-dir a --report-dir b {plan}",
        f"--unattended --report-dir --plan-only {plan}",  # a flag is not a value
    ):
        code, out = run_parse(capsys, raw)
        assert code == 2 and out["refusal"] == WC4 and out["stop_code"] is None, raw
    code, out = run_parse(capsys, f"--unattended {plan} --report-dir a --report-dir b")
    assert code == 2 and out["refusal"] == WC4 and out["report_dir_count"] == 2


def test_missing_path_and_inline_prompt_are_not_classified_by_parse(capsys, plan):
    code, out = run_parse(capsys, "--unattended --report-dir .dev/r nofile.md")
    assert code == 0 and "refusal" not in out and out["source"] == ["nofile.md"]
    code, out = run_parse(capsys, "--unattended --report-dir .dev/r fix the bug")
    assert code == 0 and "refusal" not in out
    assert out["source"] == ["fix", "the", "bug"]
    code, out = run_parse(capsys, "--unattended --report-dir .dev/r a b.md")
    assert code == 0 and out["source"] == ["a", "b.md"]
    code, out = run_parse(capsys, "--unattended --report-dir .dev/r")
    assert code == 0 and out["source"] == []


def test_force_is_e_no_ruling_and_still_reports_the_report_dir(capsys, plan):
    code, out = run_parse(capsys, f"--unattended --force --report-dir .dev/r {plan}")
    assert code == 2 and out["stop_code"] == "E-NO-RULING"
    assert out["report_dir"] == ".dev/r" and out["report_dir_count"] == 1
    code, out = run_parse(capsys, f"--unattended --report-dir .dev/r --force {plan}")
    assert out["stop_code"] == "E-NO-RULING" and out["report_dir"] == ".dev/r"
    code, out = run_parse(capsys, f"--unattended --force {plan}")
    assert code == 2 and out["stop_code"] == "E-NO-RULING"
    assert out["report_dir"] is None and out["report_dir_count"] == 0
    # attended: parse leaves --force to the protocol's own step
    code, out = run_parse(capsys, f"--force {plan}")
    assert code == 0 and out["unattended"] is False and "refusal" not in out


def test_unbalanced_quote_is_a_chat_only_refusal(capsys, plan):
    code, out = run_parse(capsys, '--unattended --report-dir "d plan.md')
    assert code == 2 and out["stop_code"] is None
    assert "unbalanced quote" in out["refusal"]
    # an apostrophe inside a word is prose, not a quote
    code, out = run_parse(capsys, "fix the user's bug")
    assert code == 0 and out["source"] == ["fix", "the", "user's", "bug"]


@pytest.mark.parametrize(
    "token",
    ["--type", "--framework", "--safe", "--with-tests", "--type=x", "--framework=y"],
)
def test_banned_legacy_tokens_in_the_option_prefix(capsys, plan, token):
    arg = token if "=" in token else f"{token} x"
    code, out = run_parse(capsys, f"--unattended --report-dir .dev/r {arg} {plan}")
    assert code == 2 and out["stop_code"] == "E-LEGACY"
    assert out["refusal"].startswith("Removed flags:")
    assert out["report_dir"] == ".dev/r"
    # after the source starts a banned token is prompt text
    code, out = run_parse(capsys, f"--unattended --report-dir .dev/r {plan} {arg}")
    assert code == 0 and "refusal" not in out and out["unattended"] is True
    code, out = run_parse(capsys, f"document the {token} migration")
    assert code == 0 and "refusal" not in out
    # without the switch the protocol's own E-LEGACY step handles it
    code, out = run_parse(capsys, f"{token} x {plan}")
    assert code == 0 and "refusal" not in out and out["unattended"] is False


def test_pass_through_options_keep_their_meaning(capsys, plan):
    code, out = run_parse(
        capsys,
        "--unattended --report-dir .dev/r --commit-tasks --skip-final-review "
        f"--ledger .dev/implement/x/progress.md --spec {plan}",
    )
    assert code == 0 and "refusal" not in out
    assert out["rest"] == [
        "--commit-tasks",
        "--skip-final-review",
        "--ledger",
        ".dev/implement/x/progress.md",
        "--spec",
        plan,
    ]
    assert out["source"] == []


def test_waive_plan_review(capsys, plan):
    code, out = run_parse(
        capsys, f"--unattended --report-dir .dev/r --waive-plan-review {plan}"
    )
    assert code == 0 and out["waive_plan_review"] is True and "refusal" not in out
    code, out = run_parse(capsys, f"--waive-plan-review {plan}")
    assert code == 2 and out["refusal"] == WAIVE and out["stop_code"] is None
    # the waiver text is checked first when both kinds of flag lack --unattended
    code, out = run_parse(capsys, f"--report-dir .dev/r --waive-plan-review {plan}")
    assert code == 2 and out["refusal"] == WAIVE
    code, out = run_parse(
        capsys,
        f"--unattended --report-dir .dev/r --waive-plan-review --plan-review r.md {plan}",
    )
    assert code == 2 and out["stop_code"] == "E-PLAN-NOT-REVIEWED"
    assert out["reason"] == "waiver-conflict" and out["report_dir"] == ".dev/r"


def test_plan_only_needs_no_plan_review(capsys, plan):
    code, out = run_parse(
        capsys, f"--unattended --report-dir .dev/r --plan-only {plan}"
    )
    assert code == 0 and out["plan_only"] is True and out["plan_review"] is None


def test_plan_review_given_twice_is_refused(capsys, plan):
    code, out = run_parse(
        capsys, f"--unattended --report-dir d --plan-review a --plan-review b {plan}"
    )
    assert code == 2 and out["stop_code"] is None and "once" in out["refusal"]


def test_plain_attended_line_changes_nothing(capsys, plan):
    code, out = run_parse(capsys, f"--resume {plan}")
    assert code == 0 and out["unattended"] is False and "refusal" not in out
    assert out["rest"] == ["--resume"] and out["source"] == [plan]
    code, out = run_parse(capsys, "")
    assert code == 0 and out["source"] == [] and out["unattended"] is False


def test_command_line_form(plan):
    cmd = [sys.executable, "-B", str(_SCRIPT), "parse", "--"]
    ok = subprocess.run(
        [*cmd, f"--unattended --report-dir .dev/r {plan}"],
        capture_output=True,
        text=True,
    )
    assert ok.returncode == 0 and json.loads(ok.stdout)["report_dir"] == ".dev/r"
    bad = subprocess.run(
        [*cmd, f"--report-dir x {plan}"], capture_output=True, text=True
    )
    assert bad.returncode == 2 and json.loads(bad.stdout)["refusal"] == FLAGS


# --- check-dir -------------------------------------------------------------------
@pytest.fixture(params=["clone", "linked-worktree"])
def repo(request, tmp_path):
    """A checkout root: ``.git`` is a directory (clone) or a file (linked worktree)."""
    root = tmp_path / "checkout"
    (root / ".dev/stories/1").mkdir(parents=True)
    (root / ".dev/stories/1/plan.md").write_text("plan\n", encoding="utf-8")
    (root / ".dev/implement/slug").mkdir(parents=True)
    (root / ".dev/tasks/to-do/TASK-WF-x-20260101-000000").mkdir(parents=True)
    if request.param == "clone":
        (root / ".git").mkdir()
    else:
        (root / ".git").write_text("gitdir: /elsewhere/.git/worktrees/w\n")
    return root


def check(capsys, repo, report_dir, **kw):
    argv = ["check-dir", "--report-dir", str(report_dir), "--root", str(repo)]
    for key, val in kw.items():
        argv += [f"--{key.replace('_', '-')}", str(val)]
    code = ur.main(argv)
    return code, capsys.readouterr().out.strip()


def test_check_dir_accepts_a_new_story_directory(capsys, repo):
    code, out = check(
        capsys,
        repo,
        repo / ".dev/stories/1/impl-1",
        source=repo / ".dev/stories/1/plan.md",
        ledger_dir=repo / ".dev/implement/slug",
        package=repo / ".dev/tasks/to-do/TASK-WF-x-20260101-000000",
    )
    assert (code, out) == (0, "OK")


def test_check_dir_accepts_an_existing_directory_and_a_relative_one(
    capsys, repo, monkeypatch
):
    (repo / ".dev/stories/1/impl-2").mkdir()
    assert check(capsys, repo, repo / ".dev/stories/1/impl-2") == (0, "OK")
    monkeypatch.chdir(repo)
    code = ur.main(["check-dir", "--report-dir", ".dev/stories/1/impl-3"])
    assert (code, capsys.readouterr().out.strip()) == (0, "OK")  # --root is the cwd


def _refusals(repo):
    d = repo / ".dev"
    (d / "real").mkdir()
    (d / "link").symlink_to(d / "real")
    (d / "blocker").write_text("a file\n", encoding="utf-8")
    (d / "stories/2").mkdir()
    (d / "stories/2/return-contract.yaml").write_text("x\n", encoding="utf-8")
    (repo / ".claude/skills").mkdir(parents=True)
    pkg = d / "tasks/to-do/TASK-WF-x-20260101-000000"
    # (id, report dir, extra check-dir arguments)
    return [
        ("git", repo / ".git/x", {}),
        ("codegraph", repo / ".codegraph/x", {}),
        ("claude-skills", repo / ".claude/skills/x", {}),
        ("claude-agents-nested", d / ".claude/agents/x", {}),
        ("claude-commands", repo / ".claude/commands/x", {}),
        ("outside-dev", repo / "out/x", {}),
        ("outside-checkout", repo.parent / "elsewhere/x", {}),
        ("dev-itself", d, {}),
        ("dotdot", f"{d}/stories/../stories/x", {}),
        ("symlink-middle", d / "link/x", {}),
        ("symlink-last", d / "link", {}),
        ("implement", d / "implement/x", {}),
        ("tasks", d / "tasks/x", {}),
        ("tasks-package", pkg / "artifacts/x", {}),
        ("holds-contract", d / "stories/2", {}),
        ("not-creatable", d / "blocker/x", {}),
        ("is-a-file", d / "blocker", {}),
        (
            "ancestor-of-source",
            d / "stories",
            {"source": d / "stories/1/plan.md"},
        ),
        ("equal-to-ledger-dir", d / "stories/led", {"ledger_dir": d / "stories/led"}),
        (
            "ancestor-of-ledger-dir-deep",
            d / "stories",
            {"ledger_dir": d / "stories/1/a/b/c"},
        ),
        ("equal-to-package", d / "stories/1", {"package": d / "stories/1"}),
        ("ancestor-of-package", d / "stories", {"package": d / "stories/1/pkg"}),
    ]


_IDS = [
    "git",
    "codegraph",
    "claude-skills",
    "claude-agents-nested",
    "claude-commands",
    "outside-dev",
    "outside-checkout",
    "dev-itself",
    "dotdot",
    "symlink-middle",
    "symlink-last",
    "implement",
    "tasks",
    "tasks-package",
    "holds-contract",
    "not-creatable",
    "is-a-file",
    "ancestor-of-source",
    "equal-to-ledger-dir",
    "ancestor-of-ledger-dir-deep",
    "equal-to-package",
    "ancestor-of-package",
]


_WHY = {
    "git": ".git/", "codegraph": ".git/", "claude-skills": ".claude/",
    "claude-agents-nested": ".claude/", "claude-commands": ".claude/",
    "outside-dev": "outside", "outside-checkout": "outside", "dev-itself": "outside",
    "dotdot": "..", "symlink-middle": "symlink", "symlink-last": "symlink",
    "implement": ".dev/implement/", "tasks": ".dev/implement/",
    "tasks-package": ".dev/implement/", "holds-contract": "return-contract.yaml",
    "not-creatable": "creatable", "is-a-file": "creatable",
    "ancestor-of-source": "source file", "equal-to-ledger-dir": "ledger directory",
    "ancestor-of-ledger-dir-deep": "ledger directory", "equal-to-package": "package",
    "ancestor-of-package": "package",
}  # fmt: skip


@pytest.mark.parametrize("case", _IDS)
def test_check_dir_refusals(capsys, repo, case):
    by_id = {c[0]: c for c in _refusals(repo)}
    _, report_dir, extra = by_id[case]
    code, out = check(capsys, repo, report_dir, **extra)
    assert code == 2, out
    assert out.startswith("unusable report directory: ") and "\n" not in out
    assert _WHY[case] in out  # refused by the rule the case is about


def test_check_dir_refusal_table_is_complete(repo):
    assert [c[0] for c in _refusals(repo)] == _IDS


def test_check_dir_nested_containment(capsys, repo):
    """MF-4: .dev/stories/ holds the source .dev/stories/1/plan.md at depth 2."""
    code, out = check(
        capsys, repo, repo / ".dev/stories", source=repo / ".dev/stories/1/plan.md"
    )
    assert code == 2 and "source file" in out
    # the same directory is fine when the source is somewhere else
    other = repo / ".dev/other/plan.md"
    other.parent.mkdir()
    other.write_text("p\n", encoding="utf-8")
    assert check(capsys, repo, repo / ".dev/stories", source=other) == (0, "OK")


def test_check_dir_uses_the_given_root_not_the_working_directory(
    capsys, repo, tmp_path, monkeypatch
):
    monkeypatch.chdir(tmp_path)  # not inside the checkout
    assert check(capsys, repo, repo / ".dev/stories/1/impl-1") == (0, "OK")
    code, out = check(capsys, repo, repo / "out/x")
    assert code == 2 and "outside" in out


@pytest.mark.skipif(os.geteuid() == 0, reason="root can write anywhere")
def test_check_dir_refuses_an_unwritable_directory(capsys, repo):
    locked = repo / ".dev/stories/locked"
    locked.mkdir()
    locked.chmod(0o500)
    try:
        code, _ = check(capsys, repo, locked)
        code2, _ = check(capsys, repo, locked / "inner")
    finally:
        locked.chmod(0o700)
    assert code == 2 and code2 == 2


# --- gate ------------------------------------------------------------------------
_STOPRULE = (
    _REPO / "src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py"
)
needs_stoprule = pytest.mark.skipif(
    not _STOPRULE.is_file(), reason="stoprule.py is absent"
)
MARKER = "MARKER-9F3A-FINDING-TEXT"


def _load_stoprule():
    spec = importlib.util.spec_from_file_location("stoprule_t", _STOPRULE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sentinel_line(review, spec, confirmed):
    return (
        f"<!-- stoprule v1 review={review} spec={spec} rubric=0123456789ab "
        f"confirmed={confirmed} late=0 minor=0 unconfirmed=0 reason=none "
        "pre_audit=PASS brief=PASS grader_model=m ratchet=off ledger=0123456789ab -->"
    )


class GateEnv:
    """A plan, a hand-built stoprule report and a stub verifier in one folder."""

    def __init__(self, root: Path):
        self.root = root
        self.plan = root / "plan.md"
        self.plan.write_text("# plan\nline two\n", encoding="utf-8")
        self.report = root / "review.md"
        self.log = root / "stub-argv.json"

    @property
    def spec12(self) -> str:
        text = self.plan.read_text(encoding="utf-8")
        return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]

    def write_report(
        self,
        verdict="PASS",
        review="2/4",
        confirmed=0,
        spec=None,
        body="",
        sentinel=True,
        last=None,
    ):
        parts = ["# Review report\n", body]
        if sentinel:
            parts.append(sentinel_line(review, spec or self.spec12, confirmed))
        parts.append(last if last is not None else f"verdict: {verdict}")
        self.report.write_text("\n".join(parts) + "\n", encoding="utf-8")
        return self.report

    def stub(self, code=0, echo=False) -> Path:
        """A verifier that logs its argument list. It exits 6 when it is given --spec,
        so a gate that passed --spec would not be accepted."""
        body = [
            "import json, sys",
            f"open({str(self.log)!r}, 'w').write(json.dumps(sys.argv[1:]))",
        ]
        if echo:  # a verifier that prints the report: the gate must not repeat it
            body += [
                "text = open(sys.argv[sys.argv.index('--report') + 1]).read()",
                "print(text); print(text, file=sys.stderr)",
            ]
        body.append(f"sys.exit(6 if '--spec' in sys.argv else {code})")
        path = self.root / "stub.py"
        path.write_text("\n".join(body) + "\n", encoding="utf-8")
        return path

    def argv(self, report=None, stub=None, waive=False):
        argv = ["gate", "--plan", str(self.plan)]
        if report is not None:
            argv += ["--report", str(report)]
        if stub is not None:
            argv += ["--stoprule-script", str(stub)]
        return argv + (["--waive-plan-review"] if waive else [])


@pytest.fixture()
def genv(tmp_path):
    return GateEnv(tmp_path)


def run_gate(capsys, argv):
    code = ur.main(argv)
    return code, json.loads(capsys.readouterr().out)


_KEYS = {
    "ok", "status", "reason", "review", "spec12", "confirmed", "check_exit", "hint",
    "waived",
}  # fmt: skip


def test_gate_accepts_a_passing_report(capsys, genv):
    report = genv.write_report(body=f"finding {MARKER}\n")
    code, out = run_gate(capsys, genv.argv(report, genv.stub(0)))
    assert code == 0 and set(out) == _KEYS
    assert out["ok"] is True and out["status"] == "ok" and out["waived"] is False
    assert out["review"] == 2 and out["confirmed"] == 0 and out["check_exit"] == 0
    assert out["spec12"] == genv.spec12 and out["hint"] is None
    # the verifier ran as: <script> check --report <report>, and nothing else
    assert json.loads(genv.log.read_text()) == ["check", "--report", str(report)]


def _fail(n, confirmed=2):
    return {"verdict": "FAIL", "review": f"{n}/4", "confirmed": confirmed}


# (id, report: kwargs | None | "missing" | "dir", stub: exit code | "absent",
#  plan present, expected status, expected reason, verifier runs)
_REFUSALS = [
    ("no-report", None, 0, True, "failed", "no-report", False),
    ("unreadable", "missing", 0, True, "failed", "unreadable", False),
    ("report-is-a-directory", "dir", 0, True, "failed", "unreadable", False),
    ("no-sentinel", {"sentinel": False}, 0, True, "failed", "not-stoprule", False),
    ("no-verdict-line", {"last": "the end"}, 0, True, "failed", "not-stoprule", False),
    ("unknown-verdict", {"last": "verdict: MAYBE"}, 0, True, "failed", "not-stoprule", False),
    ("over-cap-5", {"review": "5/4"}, 0, True, "failed", "over-cap", False),
    ("over-cap-0", {"review": "0/4"}, 0, True, "failed", "over-cap", False),
    ("over-cap-other-cap", {"review": "2/5"}, 0, True, "failed", "over-cap", False),
    ("over-cap-old-cap", {"review": "2/3"}, 0, True, "failed", "over-cap", False),
    ("fail-review-1", _fail(1), 0, True, "blocked", "fail-review-1", False),
    ("fail-review-2", _fail(2), 0, True, "blocked", "fail-review-2", False),
    ("fail-review-3", _fail(3), 0, True, "blocked", "fail-review-3", False),
    ("fail-review-4", _fail(4), 0, True, "blocked", "fail-review-4", False),
    ("plan-changed", {"spec": "0" * 12}, 0, True, "failed", "plan-changed", False),
    ("plan-unreadable", {}, 0, False, "failed", "plan-unreadable", False),
    ("verifier-missing", {}, "absent", True, "failed", "verifier-missing", False),
    ("verifier-exit-6", {}, 6, True, "failed", "tampered", True),
    ("pass-with-a-blocker", {"confirmed": 1}, 0, True, "failed", "tampered", False),
]  # fmt: skip


@pytest.mark.parametrize("case", [c[0] for c in _REFUSALS])
def test_gate_refusals(capsys, genv, case):
    _, report, stub, plan_ok, status, reason, runs = next(
        c for c in _REFUSALS if c[0] == case
    )
    if isinstance(report, dict):
        arg = genv.write_report(body=f"finding {MARKER}\n", **report)
    else:
        arg = {None: None, "missing": genv.root / "nope.md", "dir": genv.root}[report]
    if not plan_ok:
        genv.plan.unlink()
    stub_arg = genv.root / "no-such-stub.py" if stub == "absent" else genv.stub(stub)
    code, out = run_gate(capsys, genv.argv(arg, stub_arg))
    assert code == 2 and set(out) == _KEYS
    assert (out["ok"], out["status"], out["reason"]) == (False, status, reason)
    assert out["waived"] is False
    assert genv.log.exists() is runs  # no verifier run when an earlier check refuses
    assert MARKER not in json.dumps(out)


def test_gate_refusal_table_is_complete():
    assert {c[5] for c in _REFUSALS} >= {
        "no-report", "unreadable", "not-stoprule", "over-cap", "plan-changed",
        "tampered", "verifier-missing", "fail-review-1", "fail-review-2",
        "fail-review-3", "fail-review-4", "plan-unreadable",
    }  # fmt: skip


def test_gate_accepts_review_4_of_4_with_a_pass(capsys, genv):
    report = genv.write_report(review="4/4")
    code, out = run_gate(capsys, genv.argv(report, genv.stub(0)))
    assert code == 0 and out["ok"] is True and out["review"] == 4


def test_gate_fail_review_4_names_the_escalation_section(capsys, genv):
    report = genv.write_report(body=f"finding {MARKER}\n", **_fail(4))
    code, out = run_gate(capsys, genv.argv(report, genv.stub(0)))
    assert code == 2 and out["reason"] == "fail-review-4"
    assert "## Escalation to the user" in out["hint"] and str(report) in out["hint"]
    assert "fifth review" in out["hint"]
    assert (out["review"], out["confirmed"]) == (4, 2)
    for n in (1, 2, 3):  # below the cap the hint says to revise and review again
        code, out = run_gate(
            capsys, genv.argv(genv.write_report(**_fail(n)), genv.stub(0))
        )
        assert out["reason"] == f"fail-review-{n}" and "Escalation" not in out["hint"]


def test_gate_check_order(capsys, genv):
    """Each case breaks two checks: the earlier one in the order must win."""
    cases = [
        ({"review": "5/4", "verdict": "FAIL"}, "over-cap"),
        ({"verdict": "FAIL", "review": "2/4", "spec": "0" * 12}, "fail-review-2"),
        ({"spec": "0" * 12}, "plan-changed"),  # also verifier-missing below
        ({"sentinel": False, "last": "verdict: FAIL"}, "not-stoprule"),
    ]
    for kw, want in cases:
        report = genv.write_report(**kw)
        _, out = run_gate(capsys, genv.argv(report, genv.root / "absent.py"))
        assert out["reason"] == want, kw
    report = genv.write_report(confirmed=1)  # verifier-missing comes before tampered
    _, out = run_gate(capsys, genv.argv(report, genv.root / "absent.py"))
    assert out["reason"] == "verifier-missing"


def test_gate_reads_the_last_sentinel(capsys, genv):
    early = sentinel_line("1/4", genv.spec12, 0)
    report = genv.write_report(review="5/4", body=early + "\n")
    _, out = run_gate(capsys, genv.argv(report, genv.stub(0)))
    assert out["reason"] == "over-cap"


def test_gate_runs_the_verifier_without_spec_and_survives_an_edited_cited_file(
    capsys, genv
):
    cited = genv.root / "cited.py"
    cited.write_text("def f():\n    return 1\n", encoding="utf-8")
    report = genv.write_report(body="evidence: cited.py line 1\n")
    stub = genv.stub(0)
    first = run_gate(capsys, genv.argv(report, stub))
    assert json.loads(genv.log.read_text()) == ["check", "--report", str(report)]
    genv.log.unlink()
    cited.write_text(
        "def f():\n    return 2  # edited after the review\n", encoding="utf-8"
    )
    again = run_gate(capsys, genv.argv(report, stub))  # re-run of a finished plan
    assert first == again and first[0] == 0
    assert "--spec" not in json.loads(genv.log.read_text())


def test_gate_refuses_a_plan_edited_after_review(capsys, genv):
    report = genv.write_report()
    assert run_gate(capsys, genv.argv(report, genv.stub(0)))[0] == 0
    genv.plan.write_text("# plan\nline two, edited\n", encoding="utf-8")
    code, out = run_gate(capsys, genv.argv(report, genv.stub(0)))
    assert code == 2 and (out["status"], out["reason"]) == ("failed", "plan-changed")
    assert out["spec12"] == genv.spec12 and out["spec12"] != "0" * 12


def test_gate_hashes_a_crlf_plan_like_the_verifier(capsys, genv):
    genv.plan.write_bytes(b"# plan\r\nline two\r\n")
    lf = hashlib.sha256(b"# plan\nline two\n").hexdigest()[:12]
    assert ur.spec12(genv.plan) == lf == genv.spec12
    report = genv.write_report()
    assert run_gate(capsys, genv.argv(report, genv.stub(0)))[0] == 0


@needs_stoprule
def test_gate_hash_equals_the_verifiers_hash_for_a_crlf_plan(tmp_path):
    sr = _load_stoprule()
    plan = tmp_path / "crlf.md"
    plan.write_bytes("# plan\r\nsome text é\r\nend\r\n".encode("utf-8"))
    assert ur.spec12(plan) == sr.sha256_text(sr.read_text(plan))[:12]


@needs_stoprule
def test_gate_sentinel_pattern_matches_what_stoprule_writes(capsys, genv):
    sr = _load_stoprule()
    assert ur.SENTINEL_RE.pattern == sr.SENTINEL_RE.pattern
    plan_text = genv.plan.read_text(encoding="utf-8")
    begin = {
        "k": "begin", "review": 2, "cap": 4, "spec_sha": sr.sha256_text(plan_text),
        "rubric_sha": sr.sha256_text("rubric"),
    }  # fmt: skip
    vrec = {
        "k": "verdict", "value": "PASS", "reason": "none", "pre_audit": "PASS",
        "counts": {"confirmed": 0, "late": 0, "minor": 0, "unconfirmed": 0},
        "brief": "PASS", "grader_model": "m", "ratchet": "off",
    }  # fmt: skip
    head = f"# Review\n\n{sr.FENCE_OPEN}\n{sr.dump(begin)}\n{sr.dump(vrec)}\n{sr.FENCE_CLOSE}\n\n"
    text = head + sr.render_tail(sr.load_ledger(head), head)  # the verifier's own tail
    fields = ur.last_sentinel(text)
    assert fields["review"] == "2/4" and fields["confirmed"] == "0"
    assert fields["spec"] == sr.sha256_text(plan_text)[:12] == genv.spec12
    genv.report.write_text(text, encoding="utf-8")
    code, out = run_gate(capsys, genv.argv(genv.report, genv.stub(0)))
    assert code == 0 and out["review"] == 2 and out["spec12"] == genv.spec12


def test_gate_has_no_option_that_skips_it_but_the_waiver(capsys):
    with pytest.raises(SystemExit) as exc:
        ur.main(["gate", "--help"])
    assert exc.value.code == 0
    options = set(re.findall(r"--[a-z][a-z-]*", capsys.readouterr().out)) - {"--help"}
    assert options == {"--report", "--plan", "--stoprule-script", "--waive-plan-review"}


def test_gate_missing_verifier_is_not_a_pass(capsys, genv):
    report = genv.write_report()
    code, out = run_gate(capsys, genv.argv(report, genv.root / "gone.py"))
    assert code == 2 and out["ok"] is False and out["reason"] == "verifier-missing"


def test_find_verifier_uses_the_installed_copy_and_never_one_from_the_checkout(
    tmp_path, monkeypatch
):
    rel = ur.VERIFIER_REL
    home, proj = tmp_path / "home", tmp_path / "proj"
    for base in (home, proj):
        (base / ".claude" / rel).parent.mkdir(parents=True)
        (base / ".claude" / rel).write_text("# verifier\n", encoding="utf-8")
    monkeypatch.chdir(proj)  # a copy under the working directory must never be chosen
    assert ur.find_verifier(None, home) == home / ".claude" / rel
    (home / ".claude" / rel).unlink()
    assert ur.find_verifier(None, home) is None  # fails closed, no checkout fallback
    own = tmp_path / "own.py"
    own.write_text("# own\n", encoding="utf-8")
    assert ur.find_verifier(own, home) == own
    assert ur.find_verifier(tmp_path / "none.py", home) is None  # no fallback


@pytest.mark.parametrize(
    "order",
    [
        ("done",),  # a complete line with no start line
        ("done", "start"),  # the start line follows the complete line
        ("start", "done", "start"),  # a later start reopens the task
    ],
    ids=["orphan", "start-after-complete", "reopened"],
)
def test_ledger_facts_counts_a_task_complete_only_after_its_latest_start(
    order, tmp_path
):
    lines = [l_start(1) if kind == "start" else l_done(1) for kind in order]
    path = tmp_path / "progress.md"
    path.write_text(ledger_text(*lines), encoding="utf-8")
    assert ur.ledger_facts(ur.read_ledger(path))["complete"] == []


def test_gate_waiver_with_a_readable_plan_runs_no_verifier(capsys, genv):
    code, out = run_gate(capsys, genv.argv(stub=genv.stub(0), waive=True))
    assert code == 0 and set(out) == _KEYS
    assert (out["ok"], out["waived"], out["status"]) == (True, True, "ok")
    assert out["spec12"] == genv.spec12 and out["check_exit"] is None
    assert not genv.log.exists()


def test_gate_waiver_failures(capsys, genv):
    report = genv.write_report()
    code, out = run_gate(capsys, genv.argv(report, genv.stub(0), waive=True))
    assert code == 2 and (out["status"], out["reason"]) == ("failed", "waiver-conflict")
    assert out["waived"] is False and not genv.log.exists()
    genv.plan.unlink()
    code, out = run_gate(capsys, genv.argv(waive=True))
    assert code == 2 and (out["status"], out["reason"]) == ("failed", "plan-unreadable")
    assert out["waived"] is False
    # the conflict is checked before the plan is read
    _, out = run_gate(capsys, genv.argv(report, waive=True))
    assert out["reason"] == "waiver-conflict"


def test_gate_without_the_waiver_and_without_a_report_still_refuses(capsys, genv):
    code, out = run_gate(capsys, genv.argv())
    assert code == 2 and out["reason"] == "no-report" and out["waived"] is False


def test_gate_output_never_carries_finding_text(capsys, genv):
    body = f"| C1 | confirmed | {MARKER} |\n"
    for kw in ({}, _fail(3), _fail(1)):
        report = genv.write_report(body=body, **kw)
        for echo, code in ((False, 0), (True, 6)):  # a verifier that prints the report
            _, out = run_gate(capsys, genv.argv(report, genv.stub(code, echo)))
            assert MARKER not in json.dumps(out)
    # the real command line: stdout and stderr stay free of the text as well
    report = genv.write_report(body=body)
    done = subprocess.run(
        [sys.executable, "-B", str(_SCRIPT), *genv.argv(report, genv.stub(6, True))],
        capture_output=True,
        text=True,
    )
    assert done.returncode == 2 and MARKER not in done.stdout + done.stderr


def test_gate_command_line_form(genv):
    cmd = [sys.executable, "-B", str(_SCRIPT)]
    ok = subprocess.run(
        [*cmd, *genv.argv(genv.write_report(), genv.stub(0))],
        capture_output=True,
        text=True,
    )
    assert ok.returncode == 0 and json.loads(ok.stdout)["ok"] is True
    bad = subprocess.run(
        [*cmd, *genv.argv(genv.write_report(**_fail(2)), genv.stub(0))],
        capture_output=True,
        text=True,
    )
    assert bad.returncode == 2 and json.loads(bad.stdout)["status"] == "blocked"


# --- write -----------------------------------------------------------------------
HDR = "# implement ledger — source: .dev/stories/1/plan.md — created: 2026-12-14T10:00:00Z"
SHA40 = "a" * 40
PLAN_LINE = f"PLAN: sha256={'b' * 64} source_sha256={'c' * 64}"
UI07_KEYS = [
    "mode", "ledger_path", "plan_path", "plan_sha256", "plan_review", "tasks_total",
    "tasks_complete", "halted_task", "halt_reason", "stop_code", "final_review",
    "archive", "followups", "unresolved", "staging",
]  # fmt: skip
WC4_NAMES = [
    "worker_contract_version", "worker_status", "command", "report_path", "artifacts",
    "blocked_question", "reason",
]  # fmt: skip
CMD = "/sc:implement --unattended --report-dir .dev/stories/1/impl-1 plan.md"


GOOD_REVIEW = {
    "report": "review-1.md",
    "review": 1,
    "verdict": "PASS",
    "spec12": "0123456789ab",
    "check_exit": 0,
    "waived": False,
}  # what `gate` prints for a passing report


def l_start(t):
    return f"T{t}: start sha={SHA40}"


def l_done(t, verdict="compliant", status="complete", files="src/a.py"):
    return (
        f"T{t}: {status} verdict={verdict} ac=T{t}.AC1 evidence=T{t}.AC1@src/a.py:1 "
        f"extras=lint:skip,typecheck:skip,test:skip files={files}"
    )


def l_halt(t, review=5, reason="ladder-end"):
    return f"T{t}: halt review={review} reason={reason}"


def l_final(verdict="pass"):
    return f"FINAL: {verdict} evidence=src/a.py:1 state={'d' * 64}"


def ledger_text(*lines, managed=False):
    head = [HDR, PLAN_LINE] if managed else [HDR]
    return "\n".join([*head, *lines]) + "\n"


class WEnv:
    """A checkout (the ``repo`` fixture), a plan, a ledger and a private input folder."""

    def __init__(self, repo: Path, tmp_path: Path, managed=False):
        self.repo = repo
        self.managed = managed
        self.plan = repo / ".dev/stories/1/plan.md"
        self.rd = repo / ".dev/stories/1/impl-1"
        self.pkg = repo / ".dev/tasks/to-do/TASK-WF-x-20260101-000000"
        self.led = (
            self.pkg / "progress.md"
            if managed
            else repo / ".dev/implement/slug/progress.md"
        )
        self.inputs = tmp_path / "inputs"
        self.inputs.mkdir()

    @property
    def mode(self):
        return "managed" if self.managed else "legacy-file"

    def ledger(self, *lines, raw: str | None = None) -> Path:
        text = raw if raw is not None else ledger_text(*lines, managed=self.managed)
        self.led.write_text(text, encoding="utf-8")
        return self.led

    def text_file(self, name, text) -> Path:
        p = self.inputs / name
        p.write_text(text, encoding="utf-8")
        return p

    def json_file(self, name, data) -> Path:
        return self.text_file(name, json.dumps(data))

    def argv(self, stop="none", ledger=True, plan=True, total=2, mode=True,
             final="n/a", archive="n/a", extra=(), command=CMD, proof=True):  # fmt: skip
        """The ``write`` arguments. A finished run (``--stop none``) must carry the
        plan-review proof, so ``gate``'s answer is passed unless ``extra`` has one, the
        command waives, or ``proof`` is False."""
        a = ["write", "--report-dir", str(self.rd), "--root", str(self.repo)]
        if (
            proof
            and stop == "none"
            and "--plan-review-json" not in extra
            and "--plan-only" not in extra
            and not ur.command_waives(command)
        ):
            extra = [
                *extra,
                "--plan-review-json",
                str(self.json_file("proof.json", GOOD_REVIEW)),
            ]
        a += ["--command", command, "--stop", stop]
        if ledger:
            a += ["--ledger", str(self.led)]
        if plan:
            a += ["--plan", str(self.plan)]
        if total is not None:
            a += ["--tasks-total", str(total)]
        if mode:
            a += ["--mode", self.mode]
        if final:
            a += ["--final-review", final]
        if archive:
            a += ["--archive", archive]
        return a + list(extra)

    def run(self, capsys, *args, **kw):
        code = ur.main(self.argv(*args, **kw))
        cap = capsys.readouterr()
        return code, cap.out, cap.err

    @property
    def contract_file(self) -> Path:
        return self.rd / "return-contract.yaml"

    def contract(self) -> dict:
        return yaml.safe_load(self.contract_file.read_text(encoding="utf-8"))


@pytest.fixture()
def wenv(repo, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)  # --root is always given: the cwd must not matter
    return WEnv(repo, tmp_path)


_THIRD_OF_14 = [
    l_start(1), l_done(1), l_start(2), l_done(2), l_start(3),
    l_done(3, verdict="missing", status="blocked"),
    f"T3: retry n=3 step=open checkpoint={SHA40} tier=unknown",
    "T3: retry n=3 step=review",
    l_halt(3),
]  # fmt: skip

# (id, managed, ledger lines | None for no ledger, stop, tasks_total, expected)
_FACT_CASES = [
    ("legacy-halt-at-third-of-14", False, _THIRD_OF_14, "E-HALT-QA", 14,
     dict(status="blocked", reason="E-HALT-QA", done=2, halted="T3", halt="ladder-end")),
    ("managed-halt-at-third-of-14", True, _THIRD_OF_14, "E-HALT-QA", 14,
     dict(status="blocked", reason="E-HALT-QA", done=2, halted="T3", halt="ladder-end")),
    ("header-only", False, [], "E-NO-AC", 14,
     dict(status="failed", reason="E-NO-AC", done=0, halted=None, halt=None)),
    ("header-only-managed", True, [], "E-NO-AC", 14,
     dict(status="failed", reason="E-NO-AC", done=0, halted=None, halt=None)),
    ("no-ledger", False, None, "E-NO-AC", 14,
     dict(status="failed", reason="E-NO-AC", done=0, halted=None, halt=None)),
    ("latest-verdict-counts-not-complete-lines", False,
     [l_start(1), l_done(1), l_done(1), l_start(2), l_done(2, "missing", "blocked"),
      l_done(2), l_start(3), l_done(3, "extra", "blocked")],
     "E-HALT-QA", 3,
     dict(status="blocked", reason="E-HALT-QA", done=2, halted="T3", halt=None)),
    ("a-later-blocked-line-undoes-complete", False,
     [l_start(1), l_done(1), l_done(1, "missing", "blocked")], "E-HALT-QA", 2,
     dict(status="blocked", reason="E-HALT-QA", done=0, halted="T1", halt=None)),
    ("every-task-complete", False,
     [l_start(1), l_done(1), l_start(2), l_done(2), l_final("pass")], "none", 2,
     dict(status="succeeded", reason=None, done=2, halted=None, halt=None)),
    ("stop-none-with-a-halt-last-record", False, _THIRD_OF_14, "none", 14,
     dict(status="blocked", reason="E-HALT-QA", done=2, halted="T3", halt="ladder-end")),
]  # fmt: skip


@pytest.mark.parametrize("case", [c[0] for c in _FACT_CASES])
def test_write_derives_the_ledger_facts(capsys, repo, tmp_path, monkeypatch, case):
    monkeypatch.chdir(tmp_path)
    _, managed, lines, stop, total, want = next(c for c in _FACT_CASES if c[0] == case)
    env = WEnv(repo, tmp_path, managed)
    if lines is not None:
        env.ledger(*lines)
    extra = []
    if want["status"] == "blocked":
        extra = [
            "--question-file",
            str(env.text_file("q.txt", "Fix T3. Next: fix | resume")),
        ]
    final = "pass" if want["status"] == "succeeded" else "n/a"
    code, out, err = env.run(
        capsys, stop, ledger=lines is not None, total=total, extra=extra, final=final
    )
    assert code == 0, err
    c, impl = env.contract(), env.contract()["implement"]
    assert c["worker_status"] == want["status"] and c["reason"] == want["reason"]
    assert impl["tasks_total"] == total and impl["tasks_complete"] == want["done"]
    assert impl["halted_task"] == want["halted"] and impl["halt_reason"] == want["halt"]
    assert impl["mode"] == env.mode
    led = str(env.led) if lines is not None else None
    assert c["report_path"] == led and impl["ledger_path"] == led
    assert json.loads(out)["tasks_complete"] == want["done"]


def test_a_complete_line_with_no_start_line_is_not_a_finished_task(
    capsys, repo, tmp_path, monkeypatch
):
    monkeypatch.chdir(tmp_path)
    env = WEnv(repo, tmp_path, False)
    env.ledger(l_done(1))  # an orphan: no `T1: start` line, so no task ran
    code, out, err = env.run(capsys, "none", ledger=True, total=1, final="n/a")
    # the helper refuses to write a `succeeded` contract: no task is complete
    assert code == 2
    assert "--stop none needs every task complete" in err


def test_a_finished_run_without_plan_review_proof_is_refused(capsys, wenv):
    wenv.ledger(l_start(1), l_done(1))
    code, _, err = wenv.run(capsys, "none", total=1, proof=False)
    assert code == 2
    assert "a finished run needs --plan-review-json" in err
    assert not wenv.contract_file.exists()  # no contract, so nothing to admit
    code, _, err = wenv.run(capsys, "none", total=1)  # the same run with gate's answer
    assert code == 0, err
    assert wenv.contract()["implement"]["plan_review"]["verdict"] == "PASS"


@pytest.mark.parametrize(
    "review",
    [
        {},  # an empty object is not gate's answer
        {"waived": False},
        {**GOOD_REVIEW, "verdict": "FAIL"},
        {**GOOD_REVIEW, "verdict": None},
        {**GOOD_REVIEW, "check_exit": 1},
        {**GOOD_REVIEW, "check_exit": None},
        {**GOOD_REVIEW, "review": None},
        {**GOOD_REVIEW, "spec12": None},
    ],
    ids=[
        "empty",
        "waived-false",
        "fail",
        "no-verdict",
        "exit-1",
        "no-exit",
        "no-n",
        "no-hash",
    ],
)
def test_a_finished_run_needs_a_passing_gate_result_not_just_any_object(
    capsys, wenv, review
):
    wenv.ledger(l_start(1), l_done(1))
    extra = ["--plan-review-json", str(wenv.json_file("weak.json", review))]
    code, _, err = wenv.run(capsys, "none", total=1, extra=extra)
    assert code == 2 and "a finished run needs --plan-review-json" in err
    assert not wenv.contract_file.exists()


def test_a_halted_ledger_with_stop_none_still_writes_blocked_without_proof(
    capsys, wenv
):
    wenv.ledger(l_start(1), l_done(1, verdict="missing", status="blocked"), l_halt(1))
    extra = [
        "--question-file",
        str(wenv.text_file("q2.txt", "Fix T1. Next: fix | resume")),
    ]
    code, _, err = wenv.run(capsys, "none", total=1, proof=False, extra=extra)
    assert code == 0, err
    c = wenv.contract()
    assert c["worker_status"] == "blocked" and c["reason"] == "E-HALT-QA"


def test_a_stop_that_is_not_a_finish_needs_no_plan_review_proof(capsys, wenv):
    wenv.ledger(l_start(1), l_done(1, verdict="missing", status="blocked"), l_halt(1))
    extra = [
        "--question-file",
        str(wenv.text_file("q.txt", "Fix T1. Next: fix | resume")),
    ]
    code, _, err = wenv.run(capsys, "E-HALT-QA", total=1, proof=False, extra=extra)
    assert code == 0, err
    assert wenv.contract()["worker_status"] == "blocked"


def test_write_names_the_first_open_task_for_operator_review_not_run(capsys, wenv):
    wenv.ledger(
        l_start(1),
        l_done(1),
        l_start(2),
        l_done(2, "missing", "blocked"),
        l_halt(2, 2, "budget"),
    )
    q = wenv.text_file("q.txt", "Operator review did not run. Next: fix | resume")
    code, _, err = wenv.run(
        capsys,
        "E-HALT-QA",
        extra=["--halt-reason", "operator-review-not-run", "--question-file", str(q)],
    )
    assert code == 0, err
    impl = wenv.contract()["implement"]
    assert (impl["halted_task"], impl["halt_reason"]) == (
        "T2",
        "operator-review-not-run",
    )


# --- the patterns are the archive helper's, and the grammar examples parse with them
_PATTERN_NAMES = {
    "header": "_HEADER", "plan": "_PLAN", "start": "_START", "verdict": "_VERDICT",
    "ruling": "_RULING", "retry": "_RETRY", "halt": "_HALT", "final": "_FINAL",
    "archive": "_ARCH",
}  # fmt: skip
_LEDGER_MD = _REPO / "src/superclaude/skills/sc-implement-protocol/refs/ledger.md"


def test_ledger_patterns_are_the_archive_helpers_own_objects():
    aw = ur.archive_helper()
    assert Path(aw.__file__) == _SCRIPT.parent / "archive_workspace.py"
    got = dict(ur.ledger_patterns())
    assert set(got) == set(_PATTERN_NAMES)
    for kind, name in _PATTERN_NAMES.items():
        assert got[kind] is getattr(aw, name), kind
    # no second copy of a ledger pattern in the script itself
    assert "verdict=(" not in _SCRIPT.read_text(encoding="utf-8")
    assert "step=open" not in _SCRIPT.read_text(encoding="utf-8")


def test_archive_helper_load_writes_no_bytecode(monkeypatch):
    cache = _SCRIPT.parent / "__pycache__"

    def seen():
        if not cache.is_dir():
            return {}
        return {p.name: p.stat().st_mtime_ns for p in cache.glob("archive_workspace*")}

    before = seen()
    monkeypatch.setattr(ur, "_ARCHIVE_HELPER", None)
    monkeypatch.setattr(sys, "dont_write_bytecode", False)
    assert ur.archive_helper() is not None
    assert sys.dont_write_bytecode is False  # the loader restores the flag
    assert seen() == before


def _grammar_blocks() -> dict[str, list[str]]:
    text = _LEDGER_MD.read_text(encoding="utf-8")
    found = re.findall(
        r"<!-- ledger-grammar-block: ([^>]+?) -->\n```\n(.*?)\n```", text, re.S
    )
    return {name: body.splitlines() for name, body in found}


def _concrete(form: str) -> list[str]:
    lines = []
    for n in "345":
        for review in "2345":
            sup = "none" if n == "3" else f"T1_brief-{int(n) - 1}.md"
            line = (
                form.replace("<T<id>_brief-<n-1>.md|none>", sup)
                .replace("<brief path>", f"./artifacts/retries/T1_brief-{n}.md")
                .replace("<40-hex tree>", SHA40)
                .replace("<ladder entry name|unknown>", "unknown")
                .replace("<3|4|5>", n)
                .replace("<2|3|4|5>", review)
                .replace("<reason>", "ladder-end")
                .replace("<id>", "1")
            )
            assert "<" not in line, line
            lines.append(line)
    return lines


def test_every_grammar_block_example_parses_with_the_helpers_patterns():
    blocks = _grammar_blocks()
    assert set(blocks) == {"record forms", "regexes"}
    pats = dict(ur.ledger_patterns())
    forms = blocks["record forms"]
    assert len(forms) == 4 and all(f.startswith("T<id>: ") for f in forms)
    for form in forms:
        kind = "halt" if ": halt " in form else "retry"
        for line in _concrete(form):
            assert pats[kind].match(line), line
    # the regex lines of the block are the helper's patterns, character for character
    helper = {rx.pattern for rx in pats.values()}
    assert set(blocks["regexes"]) <= helper and len(blocks["regexes"]) == 2


def test_the_ledger_md_halt_examples_parse_as_halts_of_the_helper():
    retry_md = (_LEDGER_MD.parent / "retry.md").read_text(encoding="utf-8")
    block = re.search(r"```halt-examples\n(.*?)\n```", retry_md, re.S).group(1)
    pats = dict(ur.ledger_patterns())
    lines = block.splitlines()
    assert len(lines) == 22
    assert all(pats["halt"].match(x) for x in lines)


# --- the written file ------------------------------------------------------------
def test_write_a_succeeded_contract_has_the_exact_keys(capsys, wenv, monkeypatch):
    monkeypatch.setenv("UR_TEST_SECRET", "s3cr3t-value-77")
    wenv.ledger(
        l_start(1),
        l_done(1),
        l_start(2),
        l_done(2, files="src/b.py,docs/c md.md"),
        l_final(),
    )
    code, out, err = wenv.run(capsys, "none", final="pass")
    assert code == 0, err
    raw = wenv.contract_file.read_text(encoding="utf-8")
    c = yaml.safe_load(raw)
    assert list(c) == [*WC4_NAMES, "implement"]
    assert c["worker_contract_version"] == "1" and c["worker_status"] == "succeeded"
    assert c["command"] == CMD and c["reason"] is None and c["blocked_question"] is None
    assert c["report_path"] == str(wenv.led)
    assert c["artifacts"] == ["src/a.py", "src/b.py", "docs/c md.md"]
    impl = c["implement"]
    assert list(impl) == UI07_KEYS  # exactly the UI-07 keys, in order
    assert impl["staging"] == "deferred" and impl["stop_code"] is None
    assert (impl["tasks_total"], impl["tasks_complete"]) == (2, 2)
    assert impl["plan_path"] == str(wenv.plan)
    assert impl["plan_review"] == GOOD_REVIEW  # a finished run carries gate's answer
    assert impl["plan_sha256"] == hashlib.sha256(wenv.plan.read_bytes()).hexdigest()
    assert (impl["final_review"], impl["archive"]) == ("pass", "n/a")
    assert impl["followups"] == {
        "notes_files": [],
        "minor_count": 0,
        "safety_scan": "not-run",
    }
    assert impl["unresolved"] == [] and impl["halted_task"] is None
    assert "s3cr3t-value-77" not in raw and "UR_TEST_SECRET" not in raw
    assert raw.endswith("\n") and "\r" not in raw
    assert json.loads(out) == {
        "contract": str(wenv.contract_file), "worker_status": "succeeded", "reason": None,
        "tasks_total": 2, "tasks_complete": 2,
    }  # fmt: skip


def test_plan_sha256_is_of_the_bytes_and_not_the_stoprule_spec_value(capsys, wenv):
    wenv.plan.write_bytes(b"# plan\r\nline\r\n")
    wenv.ledger(l_start(1), l_done(1))
    assert wenv.run(capsys, "none", total=1)[0] == 0
    sha = wenv.contract()["implement"]["plan_sha256"]
    assert sha == hashlib.sha256(b"# plan\r\nline\r\n").hexdigest() and len(sha) == 64
    assert sha[:12] != ur.spec12(wenv.plan)  # the CRLF plan hashes differently as text


def test_write_a_hostile_question_adds_no_key_and_round_trips(capsys, wenv):
    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "budget"))
    text = (
        'Task T1 is blocked.\nreason: forged\nworker_status: succeeded\n---\n- item: "x"\n'
        "it's a \\ back\\slash\ttab\r\nnext\x85line sep \x00 nul é 😀 #hash: [a, b]\n"
        "Next: fix | resume"
    )
    q = wenv.text_file("q.txt", text)
    code, _, err = wenv.run(
        capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)]
    )
    assert code == 0, err
    c = wenv.contract()
    assert list(c) == [*WC4_NAMES, "implement"]
    assert c["worker_status"] == "blocked" and c["reason"] == "E-HALT-QA"
    body = text[
        : text.rindex("\nNext:")
    ]  # the helper replaces the executor's Next line
    assert c["blocked_question"] == (
        "Task T1, latest verdict missing (blocked), halt reason budget.\n"
        + body
        + "\nNext: fix | ruling | resume"
    )
    assert list(c["implement"]) == UI07_KEYS


def test_write_caps_the_question_and_quotes_a_hostile_command(capsys, wenv):
    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "budget"))
    q = wenv.text_file("q.txt", "x" * 5000)
    argv = wenv.argv("E-HALT-QA", total=1, extra=["--question-file", str(q)])
    argv[argv.index("--command") + 1] = 'a\nworker_status: succeeded\n"b" # c'
    assert ur.main(argv) == 0
    c = wenv.contract()
    lead = "Task T1, latest verdict missing (blocked), halt reason budget.\n"
    ending = "\nNext: fix | ruling | resume"
    assert (
        len(c["blocked_question"]) == 4000
    )  # the cap holds the lead and the ending too
    assert (
        c["blocked_question"] == lead + "x" * (4000 - len(lead) - len(ending)) + ending
    )
    assert c["command"] == 'a\nworker_status: succeeded\n"b" # c'
    assert c["worker_status"] == "blocked"


def test_write_reason_carries_the_reason_token_and_only_a_token(capsys, wenv):
    wenv.ledger(l_start(1))
    code, _, _ = wenv.run(
        capsys, "E-RESUME-NEEDED", total=1, extra=["--reason", "reviewer-down"]
    )
    assert code == 0
    c = wenv.contract()
    assert (
        c["worker_status"] == "failed"
        and c["reason"] == "E-RESUME-NEEDED reason=reviewer-down"
    )
    assert c["implement"]["stop_code"] == "E-RESUME-NEEDED"
    wenv.contract_file.unlink()
    code, _, err = wenv.run(
        capsys, "E-RESUME-NEEDED", total=1, extra=["--reason", "x\nworker_status: y"]
    )
    assert code == 2 and "--reason" in err and not wenv.contract_file.exists()


# --- atomic, once ----------------------------------------------------------------
def test_write_is_atomic_a_failed_rename_leaves_nothing(capsys, wenv, monkeypatch):
    wenv.ledger(l_start(1), l_done(1))

    def boom(src, dst):
        raise OSError(errno.EXDEV, "cross-device")

    monkeypatch.setattr(ur.os, "replace", boom)
    code, out, err = wenv.run(capsys, "none", total=1)
    assert code == 2 and out == "" and "write refused" in err
    assert list(wenv.rd.iterdir()) == []  # no contract and no temporary file
    monkeypatch.undo()
    assert wenv.run(capsys, "none", total=1)[0] == 0  # the directory is still usable
    assert [p.name for p in wenv.rd.iterdir()] == ["return-contract.yaml"]


def test_write_refuses_to_overwrite_a_contract(capsys, wenv):
    wenv.ledger(l_start(1), l_done(1))
    assert wenv.run(capsys, "none", total=1)[0] == 0
    first = wenv.contract_file.read_bytes()
    code, out, err = wenv.run(capsys, "none", total=1)
    assert code == 2 and out == "" and "already exists" in err
    assert wenv.contract_file.read_bytes() == first
    assert [p.name for p in wenv.rd.iterdir()] == ["return-contract.yaml"]


def _tree(root: Path) -> set[str]:
    return {p.relative_to(root).as_posix() for p in root.rglob("*")}


def test_write_changes_nothing_but_the_contract_and_its_directory(capsys, wenv):
    wenv.ledger(l_start(1), l_done(1), l_start(2), l_done(2))
    led_bytes = wenv.led.read_bytes()
    before = _tree(wenv.repo)
    assert wenv.run(capsys, "none", final="skipped")[0] == 0
    assert _tree(wenv.repo) - before == {
        ".dev/stories/1/impl-1", ".dev/stories/1/impl-1/return-contract.yaml",
    }  # fmt: skip
    assert before - _tree(wenv.repo) == set() and wenv.led.read_bytes() == led_bytes
    assert not any(p.name == "__pycache__" for p in wenv.repo.rglob("*"))


# --- refusals --------------------------------------------------------------------
@pytest.mark.parametrize(
    "dropped",
    ["--plan", "--tasks-total", "--mode", "--final-review", "--archive"],
)
def test_write_refuses_a_normal_stop_without_each_of_the_five_options(
    capsys, wenv, dropped
):
    wenv.ledger(l_start(1))
    argv = wenv.argv("E-HALT-QA", total=1, final="n/a", archive="n/a")
    i = argv.index(dropped)
    del argv[i : i + 2]
    if dropped == "--plan":  # a ledger without a plan is refused as well
        del argv[argv.index("--ledger") : argv.index("--ledger") + 2]
    code = ur.main(argv)
    err = capsys.readouterr().err
    assert code == 2 and "write refused" in err and dropped in err
    assert not wenv.rd.exists()  # nothing written, not even the directory


@pytest.mark.parametrize(
    "stop", ["E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-NO-RULING"]
)
def test_write_refuses_a_ledger_without_a_plan_even_for_a_pre_plan_code(
    capsys, wenv, stop
):
    wenv.ledger(l_start(1))
    code, _, err = wenv.run(
        capsys, stop, plan=False, total=None, mode=False, final=None, archive=None
    )
    assert code == 2 and "--ledger needs --plan" in err and not wenv.rd.exists()


_PRE_PLAN = [
    ("E-NO-SOURCE", [], "failed", "E-NO-SOURCE"),
    ("E-SOURCE-MISSING", [], "failed", "E-SOURCE-MISSING"),
    ("E-LEGACY", [], "failed", "E-LEGACY"),
    ("E-NO-RULING", [], "blocked", "E-NO-RULING"),
    ("E-PLAN-NOT-REVIEWED", ["--reason", "waiver-conflict"], "failed",
     "E-PLAN-NOT-REVIEWED reason=waiver-conflict"),
]  # fmt: skip


@pytest.mark.parametrize("case", _PRE_PLAN, ids=[c[0] for c in _PRE_PLAN])
def test_write_a_pre_plan_stop_needs_no_plan_and_no_ledger(capsys, wenv, case):
    stop, extra, status, reason = case
    argv = wenv.argv(stop, ledger=False, plan=False, total=None, mode=False, final=None,
                     archive=None, extra=extra)  # fmt: skip
    assert ur.main(argv) == 0, capsys.readouterr().err
    c = wenv.contract()
    assert list(c) == [*WC4_NAMES, "implement"] and list(c["implement"]) == UI07_KEYS
    assert (c["worker_status"], c["reason"]) == (status, reason)
    assert c["report_path"] is None and c["artifacts"] == []
    assert "blocked_question" in c
    if stop == "E-NO-RULING":
        q = c["blocked_question"]
        assert q == ur.NO_RULING_QUESTION and q.endswith("Next: fix")
        assert "ruling" not in q.lower() and not re.search(r"\bE-[A-Z]", q)
    else:
        assert c["blocked_question"] is None
    impl = c["implement"]
    assert (
        impl["plan_sha256"] is None
        and impl["plan_path"] is None
        and impl["mode"] is None
    )
    assert (impl["tasks_total"], impl["tasks_complete"]) == (0, 0)
    assert impl["ledger_path"] is None and impl["plan_review"] is None
    assert impl["halted_task"] is None and impl["halt_reason"] is None
    assert impl["stop_code"] == stop
    assert (impl["final_review"], impl["archive"]) == ("n/a", "n/a")
    assert impl["followups"] == {
        "notes_files": [],
        "minor_count": 0,
        "safety_scan": "not-run",
    }
    assert impl["unresolved"] == [] and impl["staging"] == "deferred"
    assert (
        sorted(p.name for p in wenv.repo.rglob("*source*")) == []
    )  # no substitute source


def test_write_a_plan_review_stop_without_the_waiver_reason_needs_the_plan(
    capsys, wenv
):
    argv = wenv.argv("E-PLAN-NOT-REVIEWED", ledger=False, plan=False, total=None, mode=False,
                     final=None, archive=None, extra=["--reason", "no-report"])  # fmt: skip
    assert ur.main(argv) == 2
    assert "--plan" in capsys.readouterr().err and not wenv.rd.exists()


def test_write_refuses_a_blocked_result_without_a_question(capsys, wenv):
    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "budget"))
    code, out, err = wenv.run(capsys, "E-HALT-QA", total=1)
    assert code == 2 and "question" in err and not wenv.rd.exists()
    blank = wenv.text_file("blank.txt", "  \n")
    code, _, err = wenv.run(
        capsys, "E-HALT-QA", total=1, extra=["--question-file", str(blank)]
    )
    assert code == 2 and not wenv.rd.exists()
    q = wenv.text_file("q.txt", "Fix T1. Next: fix | resume")
    assert (
        wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])[0]
        == 0
    )
    c = wenv.contract()
    assert c["worker_status"] == "blocked"
    assert c["blocked_question"] == (
        "Task T1, latest verdict missing (blocked), halt reason budget.\n"
        "Fix T1. Next: fix | resume\nNext: fix | ruling | resume"
    )  # an inline Next is data; only a Next line of its own is replaced
    # a question file never turns a failed result into a blocked one
    wenv.contract_file.unlink()
    assert (
        wenv.run(capsys, "E-NO-AC", total=1, extra=["--question-file", str(q)])[0] == 0
    )
    c = wenv.contract()
    assert c["worker_status"] == "failed" and c["blocked_question"] is None


@pytest.mark.parametrize(
    "stop, ledger_lines",
    [
        ("none", []),  # nothing complete and no halt: no honest status
        ("none", [l_start(1)]),
        ("E-NOT-A-CODE", []),
        ("two words", []),
    ],
)
def test_write_refuses_a_stop_it_cannot_map(capsys, wenv, stop, ledger_lines):
    wenv.ledger(*ledger_lines)
    code, _, err = wenv.run(capsys, stop, total=1)
    assert code == 2 and "write refused" in err and not wenv.rd.exists()


@pytest.mark.parametrize(
    "flag, content",
    [
        ("--followups-json", '{"safety_scan": "maybe"}'),
        ("--followups-json", '{"extra": 1}'),
        ("--followups-json", '{"minor_count": -1}'),
        ("--followups-json", "[]"),
        ("--unresolved-json", '{"a": 1}'),
        ("--unresolved-json", '["fine", ""]'),
        ("--exclude-json", '"src/a.py"'),
        ("--plan-review-json", '{"verdict": "MAYBE"}'),
        ("--plan-review-json", '{"review": 5}'),
        ("--plan-review-json", "not json"),
    ],
)
def test_write_refuses_a_malformed_input_file(capsys, wenv, flag, content):
    wenv.ledger(l_start(1), l_done(1))
    f = wenv.text_file("in.json", content)
    code, _, err = wenv.run(capsys, "none", total=1, extra=[flag, str(f)])
    assert code == 2 and flag in err and not wenv.rd.exists()
    code, _, err = wenv.run(
        capsys, "none", total=1, extra=[flag, str(wenv.inputs / "absent")]
    )
    assert code == 2 and flag in err and not wenv.rd.exists()


# --- a corrupt ledger ------------------------------------------------------------
_GOOD = ledger_text(l_start(1), l_done(1))
_CORRUPT = {
    "last-line-cut": _GOOD[:-1],
    "empty": "",
    "half-line": _GOOD + "T2: compl",
    "unparseable-line": ledger_text(l_start(1), "this is not a record"),
    "no-header": l_start(1) + "\n",
    "second-header": _GOOD + HDR + "\n",
    "blank-line": ledger_text(l_start(1), ""),
}


@pytest.mark.parametrize("case", sorted(_CORRUPT))
@pytest.mark.parametrize("stop", ["none", "E-HALT-QA"])
def test_write_a_corrupt_ledger_is_failed_and_never_repaired(capsys, wenv, case, stop):
    wenv.ledger(raw=_CORRUPT[case])
    before = wenv.led.read_bytes()
    code, _, err = wenv.run(capsys, stop, total=3)
    assert code == 0, err
    c = wenv.contract()
    assert (c["worker_status"], c["reason"]) == ("failed", "E-LEDGER-CORRUPT")
    assert (
        c["blocked_question"] is None
        and c["implement"]["stop_code"] == "E-LEDGER-CORRUPT"
    )
    assert (c["implement"]["tasks_total"], c["implement"]["tasks_complete"]) == (3, 0)
    assert c["implement"]["halted_task"] is None and c["report_path"] == str(wenv.led)
    assert wenv.led.read_bytes() == before


# --- artifacts and the checkout root ---------------------------------------------
@pytest.mark.parametrize("managed", [False, True], ids=["legacy", "managed"])
def test_write_artifacts_stay_inside_the_root_and_skip_excluded_paths(
    capsys, repo, tmp_path, monkeypatch, managed
):
    monkeypatch.chdir(tmp_path)  # the root comes from --root, not from the cwd
    env = WEnv(repo, tmp_path, managed)
    outside = tmp_path / "outside"
    outside.mkdir()
    (repo / "link").symlink_to(outside)
    files = "src/a.py,../outside.txt,/etc/hosts,ignored/out.bin,link/x.txt,.dev/x/../../src/d.py"
    env.ledger(
        l_start(1),
        l_done(1, files=files),
        l_start(2),
        l_done(2, files="src/a.py,src/e.py"),
    )
    run = env.pkg / "artifacts" if managed else env.led.parent
    for rel in ("retries/T1/notes.md", "codegraph.md"):
        (run / rel).parent.mkdir(parents=True, exist_ok=True)
        (run / rel).write_text("x\n", encoding="utf-8")
    nested = env.rd / "nested/impact-1/return-contract.yaml"
    nested.parent.mkdir(parents=True)
    nested.write_text("worker_status: succeeded\n", encoding="utf-8")
    (outside / "return-contract.yaml").write_text("x\n", encoding="utf-8")
    exclude = env.json_file("ex.json", ["ignored/out.bin", "./src/e.py"])
    code, _, err = env.run(
        capsys, "none", extra=["--exclude-json", str(exclude)],
        final="n/a" if managed else "skipped", archive="archived" if managed else "n/a",
    )  # fmt: skip
    assert code == 0, err
    notes = (run / "retries/T1/notes.md").relative_to(repo).as_posix()
    assert env.contract()["artifacts"] == [
        "src/a.py", "src/d.py", notes, (run / "codegraph.md").relative_to(repo).as_posix(),
        ".dev/stories/1/impl-1/nested/impact-1/return-contract.yaml",
    ]  # fmt: skip


def test_write_defaults_the_root_to_the_working_directory(capsys, wenv, monkeypatch):
    wenv.ledger(l_start(1), l_done(1, files="src/a.py,../outside.txt"))
    monkeypatch.chdir(wenv.repo)
    argv = wenv.argv("none", total=1)
    del argv[argv.index("--root") : argv.index("--root") + 2]
    assert ur.main(argv) == 0
    assert wenv.contract()["artifacts"] == ["src/a.py"]


# --- the contract is read by the sweep -------------------------------------------
_SWEEP = _REPO / "src/superclaude/cli/sweep/classify.py"


def _sweep_check(path: Path, all_keys: bool = True):
    """The sweep's own reader and check, imported as the installed package. A missing
    source file skips; an import error fails the test."""
    if not _SWEEP.is_file():
        pytest.skip("src/superclaude/cli/sweep/classify.py is absent")
    from superclaude.cli.sweep.classify import contract_problems
    from superclaude.cli.sweep.models import WC4_KEYS
    from superclaude.cli.sweep.probes import read_contract

    rec = read_contract(path)
    assert rec is not None
    if all_keys:  # the key check cannot pass vacuously: the reader saw all seven keys
        assert rec.keys_present == tuple(sorted(WC4_KEYS))
    return rec, contract_problems(rec, None)


def test_a_succeeded_and_a_partial_contract_have_all_seven_keys_for_the_sweep(
    capsys, wenv
):
    wenv.ledger(l_start(1), l_done(1))
    assert wenv.run(capsys, "none", total=1)[0] == 0
    rec, problems = _sweep_check(wenv.contract_file)
    assert rec.worker_status == "succeeded" and problems == ()
    assert (
        rec.reason is None and rec.blocked_question is None
    )  # null, and the keys are there
    wenv.contract_file.unlink()
    u = wenv.json_file("u.json", ["an extra run was cut by the 20 minute cap"])
    assert (
        wenv.run(capsys, "none", total=1, extra=["--unresolved-json", str(u)])[0] == 0
    )
    rec, problems = _sweep_check(wenv.contract_file)
    assert rec.worker_status == "partial" and problems == ()
    assert wenv.contract()["implement"]["unresolved"] == [
        "an extra run was cut by the 20 minute cap"
    ]
    # the check is not vacuous: the same file without its reason line has a problem
    text = wenv.contract_file.read_text(encoding="utf-8")
    wenv.contract_file.write_text(text.replace("reason: null\n", ""), encoding="utf-8")
    rec, problems = _sweep_check(wenv.contract_file, all_keys=False)
    assert "reason" not in rec.keys_present and "missing keys reason" in problems


def test_failed_and_blocked_contracts_pass_the_sweep_check(capsys, wenv):
    argv = wenv.argv("E-NO-SOURCE", ledger=False, plan=False, total=None, mode=False,
                     final=None, archive=None)  # fmt: skip
    assert ur.main(argv) == 0
    rec, problems = _sweep_check(wenv.contract_file)
    assert (rec.worker_status, rec.reason, problems) == ("failed", "E-NO-SOURCE", ())
    wenv.contract_file.unlink()
    argv = wenv.argv("E-NO-RULING", ledger=False, plan=False, total=None, mode=False,
                     final=None, archive=None)  # fmt: skip
    assert ur.main(argv) == 0
    rec, problems = _sweep_check(wenv.contract_file)
    assert (rec.worker_status, problems) == ("blocked", ())
    assert rec.blocked_question == ur.NO_RULING_QUESTION


# --- what a task completed under a Ruling, or a waiver, does to the status -------
def test_a_task_completed_under_a_ruling_makes_the_run_partial(capsys, wenv):
    wenv.ledger(
        l_start(1), l_done(1, "missing", "blocked"), "T1: Ruling: accept the gap — AC1 only — low",
        l_done(1, "missing", "complete"), l_start(2), l_done(2), l_final(),
    )  # fmt: skip
    assert wenv.run(capsys, "none", final="pass")[0] == 0
    c = wenv.contract()
    assert c["worker_status"] == "partial" and c["implement"]["tasks_complete"] == 2
    assert c["implement"]["unresolved"] == [
        "task T1 completed under an earlier Ruling line"
    ]


def test_a_waived_plan_review_never_gives_succeeded(capsys, wenv):
    wenv.ledger(l_start(1), l_done(1))
    pr = wenv.json_file("pr.json", {"waived": True})
    cmd = "/sc:implement --unattended --waive-plan-review --report-dir r plan.md"
    code = wenv.run(
        capsys, "none", total=1, extra=["--plan-review-json", str(pr)], command=cmd
    )[0]
    assert code == 0
    c = wenv.contract()
    assert c["worker_status"] == "partial"
    assert c["implement"]["plan_review"] == {
        "waived": True, "report": None, "spec12": None, "review": None,
    }  # fmt: skip
    assert c["implement"]["unresolved"] == [ur.WAIVED_LINE]


def test_a_real_plan_review_is_recorded_as_given(capsys, wenv):
    wenv.ledger(l_start(1), l_done(1))
    review = {
        "report": "r.md",
        "review": 2,
        "verdict": "PASS",
        "spec12": "0123456789ab",
        "check_exit": 0,
    }
    pr = wenv.json_file("pr.json", review)
    assert (
        wenv.run(capsys, "none", total=1, extra=["--plan-review-json", str(pr)])[0] == 0
    )
    c = wenv.contract()
    assert c["worker_status"] == "succeeded" and c["implement"]["plan_review"] == review


@pytest.mark.parametrize(
    "stop, reason, final, want",
    [
        ("E-HALT-QA", None, "n/a", "blocked"),
        ("E-NO-RULING", None, "n/a", "blocked"),
        ("index-locked", None, "n/a", "blocked"),
        ("E-ARCHIVE-BLOCKED", None, "issues", "blocked"),
        ("E-ARCHIVE-BLOCKED", None, "skipped", "failed"),
        ("E-PLAN-NOT-REVIEWED", "fail-review-3", "n/a", "blocked"),
        ("E-PLAN-NOT-REVIEWED", "fail-review-4", "n/a", "blocked"),
        ("E-PLAN-NOT-REVIEWED", "tampered", "n/a", "failed"),
        ("E-RESUME-NEEDED", "ref-failed", "n/a", "failed"),
        ("E-NO-AC", None, "n/a", "failed"),
    ],
)
def test_stop_status_maps_a_code_to_failed_or_blocked(stop, reason, final, want):
    assert ur.stop_status(stop, reason, final) == want
    assert ur.stop_status("E-MADE-UP", None, "n/a") is None


def test_write_command_line_form(wenv):
    wenv.ledger(l_start(1), l_done(1))
    done = subprocess.run(
        [sys.executable, "-B", str(_SCRIPT), *wenv.argv("none", total=1)],
        capture_output=True,
        text=True,
    )
    assert done.returncode == 0, done.stderr
    assert json.loads(done.stdout)["worker_status"] == "succeeded"
    again = subprocess.run(
        [sys.executable, "-B", str(_SCRIPT), *wenv.argv("none", total=1)],
        capture_output=True,
        text=True,
    )
    assert (
        again.returncode == 2
        and again.stdout == ""
        and "already exists" in again.stderr
    )


# --- Task 4: the closed status mapping, one row per outcome ------------------------
_TWO = [l_start(1), l_done(1), l_start(2), l_done(2)]
_RULED = [
    l_start(1), l_done(1, "missing", "blocked"), "T1: Ruling: accept the gap — AC1 only — low",
    l_done(1, "missing", "complete"), l_start(2), l_done(2),
]  # fmt: skip
_HALTED = [
    l_start(1), l_done(1), l_start(2), l_done(2, "missing", "blocked"),
    f"T2: retry n=3 step=open checkpoint={SHA40} tier=unknown", "T2: retry n=3 step=review",
    l_halt(2),
]  # fmt: skip
_WAIVE_CMD = "/sc:implement --unattended --waive-plan-review --report-dir r plan.md"
_HIT = {"notes_files": [], "minor_count": 0, "safety_scan": "hit"}
_CAP = ["extra test of T2 was cut by the 20 minute cap"]
_SUCCESS = ("succeeded", None, None, None, 0)


def _partial(n):
    return ("partial", None, None, None, n)


def _blocked(stop, halt=None, reason=None):
    return ("blocked", stop + (f" reason={reason}" if reason else ""), stop, halt, 0)


def _failed(stop, reason=None):
    return ("failed", stop + (f" reason={reason}" if reason else ""), stop, None, 0)


# (id, managed, ledger lines | None, options, (status, reason, stop_code, halt_reason, unresolved))
_ROWS = [
    ("succeeded-legacy-final-pass", False, [*_TWO, l_final()], dict(final="pass"), _SUCCESS),
    ("succeeded-legacy-one-task", False, [l_start(1), l_done(1)], dict(total=1), _SUCCESS),
    ("succeeded-legacy-final-skipped", False, _TWO, dict(final="skipped"), _SUCCESS),
    ("succeeded-managed-archived", True, _TWO, dict(final="pass", archive="archived"), _SUCCESS),
    ("succeeded-managed-already-archived", True, _TWO, dict(archive="already-archived"), _SUCCESS),
    ("partial-legacy-final-issues", False, [*_TWO, l_final("issues")], dict(final="issues"), _partial(1)),
    ("partial-completed-under-a-ruling", False, [*_RULED, l_final()], dict(final="pass"), _partial(1)),
    ("partial-safety-scan-hit", False, _TWO, dict(final="skipped", followups=_HIT), _partial(1)),
    ("partial-extras-cut-by-the-cap", False, _TWO, dict(final="skipped", unresolved=_CAP), _partial(1)),
    ("partial-optional-delegate-skipped", False, _TWO,
     dict(final="skipped", unresolved=["the optional impact delegate was skipped"]), _partial(1)),
    ("partial-plan-review-waived", False, _TWO, dict(final="skipped", command=_WAIVE_CMD), _partial(1)),
    ("partial-one-line-per-cause", False, [*_RULED, l_final("issues")],
     dict(final="issues", followups=_HIT, unresolved=_CAP, command=_WAIVE_CMD), _partial(5)),
    ("partial-the-same-cause-twice-is-one-line", False, _TWO,
     dict(final="skipped", command=_WAIVE_CMD, unresolved=[ur.WAIVED_LINE]), _partial(1)),
    ("blocked-halt-ladder-end", False, _HALTED, dict(stop="E-HALT-QA"), _blocked("E-HALT-QA", "ladder-end")),
    ("blocked-operator-review-not-run", False, _HALTED,
     dict(stop="E-HALT-QA", halt="operator-review-not-run"),
     _blocked("E-HALT-QA", "operator-review-not-run")),
    ("blocked-stop-none-with-a-halt-last-record", False, _HALTED, dict(), _blocked("E-HALT-QA", "ladder-end")),
    ("blocked-no-ruling-with-a-ledger", False, [l_start(1), l_done(1, "missing", "blocked")],
     dict(stop="E-NO-RULING", total=1), _blocked("E-NO-RULING")),
    ("blocked-archive-after-final-issues", True, _TWO,
     dict(stop="E-ARCHIVE-BLOCKED", final="issues", archive="blocked"), _blocked("E-ARCHIVE-BLOCKED")),
    *[
        (f"blocked-plan-not-reviewed-fail-review-{n}", False, None,
         dict(stop="E-PLAN-NOT-REVIEWED", reason=f"fail-review-{n}"),
         _blocked("E-PLAN-NOT-REVIEWED", reason=f"fail-review-{n}"))
        for n in (1, 2, 3, 4)
    ],
    ("blocked-index-locked", False, [l_start(1)], dict(stop="index-locked", total=1),
     ("blocked", "index-locked", None, None, 0)),
    ("blocked-waived-run-that-halts-stays-blocked", False, _HALTED,
     dict(stop="E-HALT-QA", command=_WAIVE_CMD), _blocked("E-HALT-QA", "ladder-end")),
    ("failed-archive-from-skip-final-review", True, _TWO,
     dict(stop="E-ARCHIVE-BLOCKED", final="skipped", archive="blocked"), _failed("E-ARCHIVE-BLOCKED")),
    ("failed-archive-helper-refusal", True, _TWO,
     dict(stop="E-ARCHIVE-BLOCKED", final="pass", archive="blocked"), _failed("E-ARCHIVE-BLOCKED")),
    ("failed-archive-marker", True, _TWO, dict(stop="E-ARCHIVE-MARKER", archive="blocked"),
     _failed("E-ARCHIVE-MARKER")),
    *[
        (f"failed-resume-needed-{r}", False, [l_start(1)], dict(stop="E-RESUME-NEEDED", reason=r, total=1),
         _failed("E-RESUME-NEEDED", r))
        for r in ur.RESUME_REASONS
    ],
    *[
        (f"failed-{code.lower()}", False, None, dict(stop=code), _failed(code))
        for code in (
            "E-NO-SOURCE", "E-SOURCE-MISSING", "E-NO-TASKS", "E-NO-AC", "E-LEGACY",
            "E-LEDGER-CORRUPT", "E-LEDGER-PATH", "E-MANAGED-INVALID", "E-MANAGED-CONFLICT",
            "E-PLAN-CHANGED",
        )
    ],
    ("failed-managed-review-fail-names-its-blockers", False, None,
     dict(stop="E-MANAGED-REVIEW-FAIL", reason="B1,B3"), _failed("E-MANAGED-REVIEW-FAIL", "B1,B3")),
    ("failed-commit-precondition", False, None,
     dict(stop="E-COMMIT-PRECONDITION", reason="dirty-tree"), _failed("E-COMMIT-PRECONDITION", "dirty-tree")),
    ("failed-commit-refused", False, [l_start(1)],
     dict(stop="E-COMMIT-REFUSED", reason="unsettled", total=1), _failed("E-COMMIT-REFUSED", "unsettled")),
    *[
        (f"failed-plan-not-reviewed-{r}", False, None, dict(stop="E-PLAN-NOT-REVIEWED", reason=r),
         _failed("E-PLAN-NOT-REVIEWED", r))
        for r in ur.GATE_REASONS
        if r not in ur.FAIL_REVIEW
    ],
]  # fmt: skip
_Q = "Name what is needed.\n"


def _run_row(capsys, repo, tmp_path, monkeypatch, managed, lines, opt, want):
    monkeypatch.chdir(tmp_path)
    env = WEnv(repo, tmp_path, managed)
    if lines is not None:
        env.ledger(*lines)
    extra = []
    for key, flag in (("reason", "--reason"), ("halt", "--halt-reason")):
        if key in opt:
            extra += [flag, opt[key]]
    for key in ("followups", "unresolved"):
        if key in opt:
            extra += [f"--{key}-json", str(env.json_file(f"{key}.json", opt[key]))]
    if want[0] == "blocked":
        extra += ["--question-file", str(env.text_file("q.txt", _Q))]
    before = env.led.read_bytes() if lines is not None else None
    code, _, err = env.run(
        capsys, opt.get("stop", "none"), ledger=lines is not None, total=opt.get("total", 2),
        final=opt.get("final", "n/a"), archive=opt.get("archive", "n/a"), extra=extra,
        command=opt.get("command", CMD),
    )  # fmt: skip
    assert code == 0, err
    c = env.contract()
    impl = c["implement"]
    got = (
        c["worker_status"],
        c["reason"],
        impl["stop_code"],
        impl["halt_reason"],
        len(impl["unresolved"]),
    )
    assert got == want
    assert (
        list(c) == [*WC4_NAMES, "implement"] and list(impl) == UI07_KEYS
    )  # no other key
    assert (c["blocked_question"] is not None) == (want[0] == "blocked")
    assert impl["staging"] == "deferred"
    if before is not None:
        assert env.led.read_bytes() == before  # the helper never writes the ledger
    return env, c


@pytest.mark.parametrize("row", _ROWS, ids=[r[0] for r in _ROWS])
def test_write_maps_every_outcome_to_its_status(
    capsys, repo, tmp_path, monkeypatch, row
):
    _run_row(capsys, repo, tmp_path, monkeypatch, *row[1:])


def test_write_the_waived_mapping_and_the_one_unresolved_line(
    capsys, repo, tmp_path, monkeypatch
):
    row = next(r for r in _ROWS if r[0] == "partial-plan-review-waived")
    env, c = _run_row(capsys, repo, tmp_path, monkeypatch, *row[1:])
    assert c["implement"]["plan_review"] == ur.WAIVED_REVIEW
    assert c["implement"]["unresolved"] == [ur.WAIVED_LINE]


def test_a_waived_run_that_halts_keeps_blocked_and_the_waived_mapping(
    capsys, repo, tmp_path, monkeypatch
):
    row = next(
        r for r in _ROWS if r[0] == "blocked-waived-run-that-halts-stays-blocked"
    )
    _, c = _run_row(capsys, repo, tmp_path, monkeypatch, *row[1:])
    assert (
        c["worker_status"] == "blocked"
        and c["implement"]["plan_review"] == ur.WAIVED_REVIEW
    )
    assert c["implement"]["unresolved"] == []  # a halted run has no partial causes


def test_the_helper_maps_a_closed_set_of_stop_codes():
    """Every E-* code of the STOP table in SKILL.md has a mapping in the helper."""
    skill = (_REPO / "src/superclaude/skills/sc-implement-protocol/SKILL.md").read_text(
        encoding="utf-8"
    )
    table = skill.split("## STOP table", 1)[1].split("\n\n", 2)[1]  # the table block
    codes = re.findall(r"^\| `(E-[A-Z-]+)` \|", table, re.M)
    assert len(codes) >= 18 and "E-HALT-QA" in codes and "E-COMMIT-REFUSED" in codes
    unmapped = [c for c in codes if ur.stop_status(c, None, "n/a") is None]
    assert unmapped == []
    # the helper holds more tokens than the table, and every table row runs through write
    assert ur.stop_status("index-locked", None, "n/a") == "blocked"
    assert ur.stop_status("E-PLAN-NOT-REVIEWED", "fail-review-1", "n/a") == "blocked"
    assert ur.stop_status("E-PLAN-NOT-REVIEWED", "no-report", "n/a") == "failed"
    assert set(codes) <= {r[4][2] for r in _ROWS}


# --- every halt line of refs/retry.md ----------------------------------------------
_RETRY_MD = _REPO / "src/superclaude/skills/sc-implement-protocol/refs/retry.md"


def _halt_examples() -> list[str]:
    block = re.search(
        r"```halt-examples\n(.*?)```", _RETRY_MD.read_text(encoding="utf-8"), re.S
    )
    return block.group(1).splitlines()


@pytest.mark.parametrize("stop", ["E-HALT-QA", "none"])
@pytest.mark.parametrize("line", _halt_examples())
def test_every_halt_example_is_blocked_with_the_right_ending(capsys, wenv, line, stop):
    reason = line.rsplit("reason=", 1)[1]
    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), line)
    q = wenv.text_file(
        "q.txt", "Decide what to do with T1.\nNext: ruling"
    )  # the helper replaces it
    code, _, err = wenv.run(capsys, stop, total=1, extra=["--question-file", str(q)])
    assert code == 0, err
    c = wenv.contract()
    impl = c["implement"]
    assert (c["worker_status"], c["reason"], impl["stop_code"]) == (
        "blocked",
        "E-HALT-QA",
        "E-HALT-QA",
    )
    assert (impl["halted_task"], impl["halt_reason"]) == ("T1", reason)
    question = c["blocked_question"]
    assert question.startswith(
        f"Task T1, latest verdict missing (blocked), halt reason {reason}.\n"
    )
    if reason in (
        "no-snapshot",
        "head-moved",
        "no-evidence",
    ):  # a Ruling cannot accept these
        assert (
            question.endswith("\nNext: fix | resume")
            and "ruling" not in question.lower()
        )
    else:
        assert question.endswith("\nNext: fix | ruling | resume")
    assert question.count("\nNext:") == 1


def test_the_ineligible_halt_reasons_are_halts_the_retry_ladder_writes():
    reasons = {x.rsplit("reason=", 1)[1] for x in _halt_examples()}
    assert (
        set(ur.INELIGIBLE_HALTS)
        == {"no-snapshot", "head-moved", "no-evidence"}
        <= reasons
    )


def test_index_locked_is_blocked_and_carries_the_lock_path(capsys, wenv):
    wenv.ledger(l_start(1))
    lock = wenv.repo / ".git/index.lock"
    q = wenv.text_file(
        "q.txt",
        f"A git lock is still present: {lock} (age 95 seconds).\nNext: fix | ruling | resume",
    )
    code, _, err = wenv.run(
        capsys, "index-locked", total=1, extra=["--question-file", str(q)]
    )
    assert code == 0, err
    c = wenv.contract()
    assert (c["worker_status"], c["reason"], c["implement"]["stop_code"]) == (
        "blocked",
        "index-locked",
        None,
    )
    assert (
        str(lock) in c["blocked_question"] and "age 95 seconds" in c["blocked_question"]
    )
    assert c["blocked_question"].endswith("\nNext: fix | ruling | resume")
    assert not c["blocked_question"].startswith("Task")  # a lock names no task


def test_a_hostile_question_file_cannot_change_status_reason_or_a_key(capsys, wenv):
    wenv.ledger(
        l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "no-snapshot")
    )
    text = "worker_status: succeeded\nreason: null\nstop_code: none\nstaging: now\n- x\nNext: fix | ruling | resume"
    q = wenv.text_file("q.txt", text)
    assert (
        wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])[0]
        == 0
    )
    c = wenv.contract()
    assert (c["worker_status"], c["reason"], c["implement"]["stop_code"]) == (
        "blocked",
        "E-HALT-QA",
        "E-HALT-QA",
    )
    assert (
        list(c) == [*WC4_NAMES, "implement"] and c["implement"]["staging"] == "deferred"
    )
    assert (
        "worker_status: succeeded\nreason: null" in c["blocked_question"]
    )  # kept as data
    assert c["blocked_question"].endswith(
        "\nNext: fix | resume"
    )  # the helper's ending, not the file's
    # on a stop that fails, the same file is not used at all
    wenv.contract_file.unlink()
    assert (
        wenv.run(capsys, "E-NO-AC", total=1, extra=["--question-file", str(q)])[0] == 0
    )
    c = wenv.contract()
    assert (c["worker_status"], c["blocked_question"]) == ("failed", None)


@pytest.mark.parametrize(
    "body",
    ["", "   \n", "Next: fix | resume\n", "\nNext: fix\nNext: resume\n"],
)
def test_a_question_file_with_no_text_of_its_own_is_refused(capsys, wenv, body):
    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "budget"))
    q = wenv.text_file("q.txt", body)
    code, _, err = wenv.run(
        capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)]
    )
    assert code == 2 and "question" in err and not wenv.rd.exists()


# --- a repeat run of finished work ---------------------------------------------------
def test_a_repeat_run_of_finished_work_is_succeeded_and_the_old_directory_is_refused(
    capsys, wenv
):
    wenv.ledger(*_TWO, l_final())
    led = wenv.led.read_bytes()
    assert wenv.run(capsys, "none", final="pass")[0] == 0
    first = wenv.contract()
    assert (
        first["worker_status"] == "succeeded"
        and first["implement"]["tasks_complete"] == 2
    )
    again = wenv.repo / ".dev/stories/1/impl-2"  # a new directory for the repeat run
    argv = wenv.argv("none", final="pass")
    argv[argv.index("--report-dir") + 1] = str(again)
    assert ur.main(argv) == 0
    capsys.readouterr()
    second = yaml.safe_load(
        (again / "return-contract.yaml").read_text(encoding="utf-8")
    )
    assert second["worker_status"] == "succeeded" and wenv.led.read_bytes() == led
    for d in (wenv.rd, again):  # the old directory is refused by check-dir
        code, out = check(capsys, wenv.repo, d)
        assert code == 2 and "return-contract.yaml" in out


# --- a finished run must be backed by the options and the ledger ----------------------
@pytest.mark.parametrize(
    "managed, lines, opt, want",
    [
        (True, _TWO, dict(archive="n/a"), "--archive"),
        (True, _TWO, dict(archive="blocked"), "--archive"),
        (True, _TWO, dict(archive="archived", final="issues"), "E-ARCHIVE-BLOCKED"),
        (False, _TWO, dict(final="n/a"), "2 or more tasks"),
        (False, _TWO, dict(final="not-run"), "2 or more tasks"),
        (False, _TWO, dict(final="pass"), "FINAL line"),  # no FINAL line in the ledger
        (False, [*_TWO, l_final("issues")], dict(final="pass"), "FINAL line"),
        (False, [*_TWO, l_final("pass")], dict(final="issues"), "FINAL line"),
    ],
)
def test_stop_none_is_refused_when_the_run_is_not_backed_as_finished(
    capsys, repo, tmp_path, monkeypatch, managed, lines, opt, want
):
    monkeypatch.chdir(tmp_path)
    env = WEnv(repo, tmp_path, managed)
    env.ledger(*lines)
    code, _, err = env.run(capsys, "none", **opt)
    assert code == 2 and want in err and not env.rd.exists()


@pytest.mark.parametrize(
    "stop, extra, want",
    [
        ("E-RESUME-NEEDED", [], "E-RESUME-NEEDED needs --reason"),
        ("E-RESUME-NEEDED", ["--reason", "tired"], "E-RESUME-NEEDED needs --reason"),
        ("E-PLAN-NOT-REVIEWED", [], "gate --reason"),
        ("E-PLAN-NOT-REVIEWED", ["--reason", "fail-review-5"], "gate --reason"),
        ("E-NO-AC", ["--halt-reason", "budget"], "--halt-reason goes only"),
        ("none", ["--halt-reason", "budget"], "--halt-reason goes only"),
    ],
)
def test_write_refuses_a_reason_the_stop_does_not_allow(
    capsys, wenv, stop, extra, want
):
    wenv.ledger(l_start(1), l_done(1))
    code, _, err = wenv.run(capsys, stop, total=1, extra=extra)
    assert code == 2 and want in err and not wenv.rd.exists()


# --- the waiver read from the --command line (N2) --------------------------------------
@pytest.mark.parametrize(
    "command, want",
    [
        ("/sc:implement --unattended --waive-plan-review --report-dir r plan.md", True),
        ("--unattended --report-dir r --waive-plan-review plan.md", True),
        ("/sc:implement --unattended --report-dir r plan.md", False),
        (
            '/sc:implement --unattended --report-dir r "--waive-plan-review" plan.md',
            False,
        ),
        (
            "/sc:implement --unattended --report-dir r write about --waive-plan-review",
            False,
        ),
        (
            "/sc:implement --unattended --report-dir r --plan-review rep.md plan.md",
            False,
        ),
    ],
)
def test_command_waives_reads_a_standalone_unquoted_option_token(command, want):
    assert ur.command_waives(command) is want


def test_command_waives_finds_the_token_after_one_existing_file(plan):
    assert ur.command_waives(
        f"/sc:implement --unattended --report-dir r {plan} --waive-plan-review"
    )
    with pytest.raises(ur.Refuse):
        ur.command_waives('/sc:implement --unattended "unclosed')


def test_a_command_waiver_without_plan_review_json_is_a_waived_partial(capsys, wenv):
    wenv.ledger(l_start(1), l_done(1))
    code, _, err = wenv.run(capsys, "none", total=1, command=_WAIVE_CMD)
    assert code == 0, err
    c = wenv.contract()
    assert (
        c["worker_status"] == "partial"
        and c["implement"]["plan_review"] == ur.WAIVED_REVIEW
    )
    assert c["implement"]["unresolved"] == [ur.WAIVED_LINE]


@pytest.mark.parametrize(
    "command, review",
    [
        (_WAIVE_CMD, {"waived": False}),
        (
            _WAIVE_CMD,
            {
                "report": "r.md",
                "review": 2,
                "verdict": "PASS",
                "spec12": "0123456789ab",
                "check_exit": 0,
            },
        ),
        (CMD, {"waived": True}),
        (
            '/sc:implement --unattended --report-dir r "--waive-plan-review" plan.md',
            {"waived": True},
        ),
    ],
)
def test_a_waiver_that_disagrees_with_the_command_line_is_refused(
    capsys, wenv, command, review
):
    wenv.ledger(l_start(1), l_done(1))
    pr = wenv.json_file("pr.json", review)
    code, _, err = wenv.run(
        capsys, "none", total=1, extra=["--plan-review-json", str(pr)], command=command
    )
    assert code == 2 and "waive" in err and not wenv.rd.exists()


def test_a_waiver_conflict_stop_is_failed_whatever_the_command_carries(capsys, wenv):
    both = "/sc:implement --unattended --waive-plan-review --plan-review rep.md --report-dir r plan.md"
    code, _, err = wenv.run(
        capsys, "E-PLAN-NOT-REVIEWED", ledger=False, total=2, command=both,
        extra=["--reason", "waiver-conflict"],
    )  # fmt: skip
    assert code == 0, err
    c = wenv.contract()
    assert (c["worker_status"], c["reason"]) == (
        "failed",
        "E-PLAN-NOT-REVIEWED reason=waiver-conflict",
    )
    assert c["implement"]["plan_review"] is None


# --- a blocked result needs a question source (F3) -------------------------------------
def test_only_the_force_stop_has_a_fixed_question(capsys, wenv):
    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"))
    code, _, err = wenv.run(
        capsys, "E-NO-RULING", total=1
    )  # a plan and a ledger: no fixed text
    assert code == 2 and "question" in err and not wenv.rd.exists()
    q = wenv.text_file("q.txt", "Some other text.\nNext: ruling")
    argv = wenv.argv("E-NO-RULING", ledger=False, plan=False, total=None, mode=False, final=None,
                     archive=None, extra=["--question-file", str(q)])  # fmt: skip
    assert ur.main(argv) == 0  # --force: no plan, so the fixed text wins over any file
    assert wenv.contract()["blocked_question"] == ur.NO_RULING_QUESTION


# --- the whole flow in a git repository (parse, check-dir, gate, write) ------------------
_PLAN_TEXT = (
    "# Two task plan\n\n## Task 1: first\nAcceptance criteria:\n- AC1 the first thing works\n\n"
    "## Task 2: second\nAcceptance criteria:\n- AC1 the second thing works\n"
)
_GIT_ENV = {
    "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.invalid", "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.invalid",
}  # fmt: skip


def _git(repo: Path, *args) -> str:
    done = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=True,
        env={**os.environ, **_GIT_ENV},
    )  # fmt: skip
    return done.stdout


_RULING_AFTER_HALT = [
    l_start(1), l_done(1), l_start(2), l_done(2, "missing", "blocked"),
    f"T2: retry n=5 step=open checkpoint={SHA40} tier=unknown", "T2: retry n=5 step=review",
    l_done(2, "missing", "blocked"), "T2: Ruling: accept the gap — AC1 only — low",
    "T2: halt review=5 reason=ladder-end",
]  # fmt: skip
# (id, ledger lines, stop, extra options, final review, wanted status)
_FLOW = [
    ("succeeded", [*_TWO, l_final()], "none", [], "pass", "succeeded"),
    ("partial", [*_RULED, l_final()], "none", [], "pass", "partial"),
    ("resume-after-an-eligible-ruling", [
        l_start(1), l_done(1), l_start(2), l_done(2, "missing", "blocked"),
        f"T2: retry n=5 step=open checkpoint={SHA40} tier=unknown", "T2: retry n=5 step=review",
        l_done(2, "missing", "blocked"), l_halt(2), "T2: Ruling: accept the gap — AC1 only — low",
        l_done(2, "missing", "complete"), l_final(),
    ], "none", [], "pass", "partial"),
    ("blocked-no-ruling", _HALTED, "E-HALT-QA", ["--halt-reason", "operator-review-not-run"], "n/a", "blocked"),
    ("blocked-with-an-ineligible-ruling", _RULING_AFTER_HALT, "E-HALT-QA", [], "n/a", "blocked"),
    ("failed-resume-needed", [l_start(1)], "E-RESUME-NEEDED", ["--reason", "reviewer-down"], "n/a", "failed"),
    ("failed-no-ac", [], "E-NO-AC", [], "n/a", "failed"),
]  # fmt: skip


@pytest.mark.parametrize("case", _FLOW, ids=[c[0] for c in _FLOW])
def test_the_whole_flow_changes_nothing_in_git_but_adds_the_contract(
    capsys, tmp_path, monkeypatch, case
):
    name, lines, stop, extra, final, want = case
    root = tmp_path / "real"
    (root / ".dev/stories/1").mkdir(parents=True)
    (root / ".dev/implement/slug").mkdir(parents=True)
    subprocess.run(
        ["git", "init", "-q", str(root)], check=True, env={**os.environ, **_GIT_ENV}
    )
    genv = GateEnv(root / ".dev/stories/1")
    genv.log = (
        tmp_path / "stub-argv.json"
    )  # the verifier's log stays out of the checkout
    genv.plan.write_text(_PLAN_TEXT, encoding="utf-8")
    report, stub = genv.write_report(), genv.stub(0)
    ledger = root / ".dev/implement/slug/progress.md"
    ledger.write_text(ledger_text(*lines), encoding="utf-8")
    monkeypatch.chdir(root)
    rd = root / f".dev/stories/1/impl-{name}"
    # parse, check-dir and gate, as the executor runs them before it builds anything
    line = f"--unattended --report-dir {rd} --plan-review {report} {genv.plan}"
    assert ur.main(["parse", "--", line]) == 0
    parsed = json.loads(capsys.readouterr().out)
    assert parsed["report_dir"] == str(rd) and parsed["source"] == [str(genv.plan)]
    assert (
        check(capsys, root, rd, ledger_dir=ledger.parent, source=genv.plan)[1] == "OK"
    )
    assert (
        ur.main(
            [
                "gate",
                "--report",
                str(report),
                "--plan",
                str(genv.plan),
                "--stoprule-script",
                str(stub),
            ]
        )
        == 0
    )
    gate = json.loads(capsys.readouterr().out)
    review = {"report": str(report), "review": gate["review"], "verdict": "PASS",
              "spec12": gate["spec12"], "check_exit": gate["check_exit"]}  # fmt: skip
    (tmp_path / "pr.json").write_text(json.dumps(review), encoding="utf-8")
    (tmp_path / "q.txt").write_text("Say what is needed for T2.\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "fixture")
    head, ledger_bytes = _git(root, "rev-parse", "HEAD"), ledger.read_bytes()
    before = set(_git(root, "status", "--porcelain", "-uall").splitlines())
    argv = [
        "write", "--report-dir", str(rd), "--root", str(root), "--ledger", str(ledger),
        "--plan", str(genv.plan), "--tasks-total", "2", "--mode", "legacy-file",
        "--final-review", final, "--archive", "n/a", "--stop", stop, "--command",
        f"/sc:implement {line}", "--plan-review-json", str(tmp_path / "pr.json"), *extra,
    ]  # fmt: skip
    if want == "blocked":
        argv += ["--question-file", str(tmp_path / "q.txt")]
    assert ur.main(argv) == 0, capsys.readouterr().err
    capsys.readouterr()
    contract = yaml.safe_load((rd / "return-contract.yaml").read_text(encoding="utf-8"))
    impl = contract["implement"]
    assert contract["worker_status"] == want and impl["staging"] == "deferred"
    assert (impl["tasks_total"], impl["plan_review"]["spec12"]) == (2, gate["spec12"])
    if name == "succeeded":
        assert impl["tasks_complete"] == 2
    assert _git(root, "rev-parse", "HEAD") == head  # no commit
    assert _git(root, "diff", "--cached", "--name-only") == ""  # nothing staged
    assert ledger.read_bytes() == ledger_bytes
    rel = rd.relative_to(root).as_posix()
    assert set(_git(root, "status", "--porcelain", "-uall").splitlines()) - before == {
        f"?? {rel}/return-contract.yaml"
    }  # the only new file is the contract


# --- no source, a refused line, a reused directory (the pre-plan stops) -----------------
_NO_PLAN = dict(
    ledger=False, plan=False, total=None, mode=False, final=None, archive=None
)


@pytest.mark.parametrize(
    "name, source, stop, status",
    [
        ("empty-source", "", "E-NO-SOURCE", "failed"),
        ("inline-prompt", "add a login page to the site", "E-NO-SOURCE", "failed"),
        ("missing-path", "/nonexistent/plan.md", "E-SOURCE-MISSING", "failed"),
    ],
)
def test_no_source_runs_parse_check_dir_and_write_without_a_plan(
    capsys, wenv, name, source, stop, status
):
    rd = wenv.rd
    assert ur.main(["parse", "--", f"--unattended --report-dir {rd} {source}"]) == 0
    parsed = json.loads(capsys.readouterr().out)
    assert (
        "refusal" not in parsed and parsed["source"] == source.split()
    )  # parse does not classify it
    assert check(capsys, wenv.repo, rd, source=wenv.plan)[1] == "OK"
    code, _, err = wenv.run(capsys, stop, **_NO_PLAN)
    assert code == 0, err
    c = wenv.contract()
    assert (c["worker_status"], c["reason"], c["blocked_question"]) == (
        status,
        stop,
        None,
    )
    impl = c["implement"]
    assert (
        impl["plan_sha256"],
        impl["plan_path"],
        impl["mode"],
        impl["tasks_total"],
    ) == (None, None, None, 0)
    assert [
        p for p in wenv.repo.rglob("*") if "source" in p.name
    ] == []  # no substitute source
    rec, problems = _sweep_check(wenv.contract_file)
    assert problems == () and rec.worker_status == status
    code, out = check(capsys, wenv.repo, rd)  # a reused directory is refused
    assert code == 2 and "return-contract.yaml" in out
    assert wenv.run(capsys, stop, **_NO_PLAN)[0] == 2  # and so is a second write


def test_a_legacy_flag_and_force_are_refused_by_parse_and_still_get_a_contract(
    capsys, wenv
):
    rd = wenv.rd
    assert (
        ur.main(["parse", "--", f"--unattended --report-dir {rd} --type x {wenv.plan}"])
        == 2
    )
    assert json.loads(capsys.readouterr().out)["stop_code"] == "E-LEGACY"
    assert wenv.run(capsys, "E-LEGACY", **_NO_PLAN)[0] == 0
    c = wenv.contract()
    assert (c["worker_status"], c["reason"]) == ("failed", "E-LEGACY")
    assert _sweep_check(wenv.contract_file)[1] == ()
    wenv.contract_file.unlink()
    assert (
        ur.main(["parse", "--", f"--unattended --force --report-dir {rd} {wenv.plan}"])
        == 2
    )
    parsed = json.loads(capsys.readouterr().out)
    assert (parsed["stop_code"], parsed["report_dir"], parsed["report_dir_count"]) == (
        "E-NO-RULING",
        str(rd),
        1,
    )
    assert wenv.run(capsys, "E-NO-RULING", **_NO_PLAN)[0] == 0
    c = wenv.contract()
    q = c["blocked_question"]
    assert c["worker_status"] == "blocked" and q == ur.NO_RULING_QUESTION and q
    assert (
        "ruling" not in q.lower()
        and not re.search(r"\bE-[A-Z]", q)
        and "create a new Task" not in q
    )
    rec, problems = _sweep_check(wenv.contract_file)
    assert problems == () and rec.blocked_question == q


@pytest.mark.parametrize(
    "line",
    [
        "--unattended {plan}",
        "--unattended --report-dir a --report-dir b {plan}",
        '--unattended --report-dir "unclosed {plan}',
    ],
)
def test_a_missing_or_duplicate_report_dir_or_a_bad_quote_writes_no_contract(
    capsys, wenv, line
):
    before = _tree(wenv.repo)
    assert ur.main(["parse", "--", line.format(plan=wenv.plan)]) == 2
    assert json.loads(capsys.readouterr().out)["refusal"]
    assert _tree(wenv.repo) == before  # chat only: no contract and no directory


def test_write_refuses_a_ledger_without_a_plan_for_every_pre_plan_stop(capsys, wenv):
    wenv.ledger(l_start(1))
    argv = wenv.argv(
        "E-NO-SOURCE", plan=False, total=None, mode=False, final=None, archive=None
    )
    assert ur.main(argv) == 2 and not wenv.rd.exists()


# --- Task 5: the plan-only preflight -----------------------------------------------
PF_KEYS = [*UI07_KEYS, "plan_only", "preflight"]
_REVIEW = {"report": "r.md", "review": 2, "verdict": "PASS", "spec12": "a" * 12, "check_exit": 0,
           "waived": False}  # fmt: skip
_PF_WAIVE_CMD = (
    "/sc:implement --unattended --plan-only --waive-plan-review --report-dir r plan.md"
)
_PF_CMD = "/sc:implement --unattended --plan-only --report-dir r plan.md"


def pf_run(env, capsys, name, stop="none", *, review=None, question=True, plan_only=True,
           command=_PF_CMD, extra=(), **kw):  # fmt: skip
    """Run ``write`` (plan-only by default) into ``.dev/stories/1/<name>``; return the
    exit code, the error text and the contract (None when nothing was written)."""
    argv = env.argv(stop, command=command, extra=list(extra), proof=False, **kw)
    rd = env.repo / ".dev/stories/1" / name
    argv[argv.index("--report-dir") + 1] = str(rd)
    if plan_only:
        argv.append("--plan-only")
    if review is not None:
        argv += [
            "--plan-review-json",
            str(env.json_file(f"{name}-review.json", review)),
        ]
    if question:
        argv += [
            "--question-file",
            str(env.text_file(f"{name}-q.txt", "Say what is needed.\n")),
        ]
    code = ur.main(argv)
    err = capsys.readouterr().err
    out = rd / "return-contract.yaml"
    return (
        code,
        err,
        (yaml.safe_load(out.read_text(encoding="utf-8")) if out.is_file() else None),
    )


def pin_line(plan: Path, source: Path | None = None) -> str:
    src = hashlib.sha256(source.read_bytes()).hexdigest() if source else "c" * 64
    return f"PLAN: sha256={hashlib.sha256(plan.read_bytes()).hexdigest()} source_sha256={src}"


def test_parse_plan_only_needs_no_report_and_takes_the_waiver(capsys, plan):
    base = f"--unattended --report-dir .dev/r --plan-only {plan}"
    code, out = run_parse(capsys, base)
    assert code == 0 and out["plan_only"] is True and out["plan_review"] is None
    assert out["waive_plan_review"] is False and "refusal" not in out
    code, out = run_parse(
        capsys,
        f"--unattended --report-dir .dev/r --plan-only --plan-review r.md {plan}",
    )
    assert code == 0 and out["plan_only"] is True and out["plan_review"] == "r.md"
    code, out = run_parse(
        capsys,
        f"--unattended --report-dir .dev/r --plan-only --waive-plan-review {plan}",
    )
    assert (
        code == 0
        and out["plan_only"]
        and out["waive_plan_review"]
        and "refusal" not in out
    )
    assert out["source"] == [plan]


def test_parse_plan_only_without_unattended_is_refused(capsys, plan):
    code, out = run_parse(capsys, f"--plan-only {plan}")
    assert code == 2 and out["refusal"] == FLAGS and out["stop_code"] is None
    code, out = run_parse(
        capsys, f"--plan-only --report-dir .dev/r --plan-review r.md {plan}"
    )
    assert code == 2 and out["refusal"] == FLAGS
    code, out = run_parse(
        capsys, f"--plan-only --waive-plan-review {plan}"
    )  # the waiver text is first
    assert code == 2 and out["refusal"] == WAIVE


def test_parse_plan_only_after_one_existing_file(capsys, plan):
    code, out = run_parse(
        capsys, f"{plan} --unattended --report-dir .dev/r --plan-only"
    )
    assert code == 0 and out["plan_only"] is True and out["source"] == [plan]


def test_preflight_ready_with_and_without_a_report(capsys, wenv):
    before = _tree(wenv.repo)
    code, err, c = pf_run(wenv, capsys, "pf-rep", ledger=False, review=_REVIEW)
    assert code == 0, err
    impl = c["implement"]
    assert list(c) == [*WC4_NAMES, "implement"] and list(impl) == PF_KEYS
    assert (c["worker_status"], c["reason"], c["report_path"], c["artifacts"]) == (
        "succeeded",
        None,
        None,
        [],
    )
    assert (impl["plan_only"], impl["preflight"], impl["staging"]) == (
        True,
        "ready",
        "deferred",
    )
    assert (impl["tasks_total"], impl["tasks_complete"], impl["stop_code"]) == (
        2,
        0,
        None,
    )
    assert impl["plan_sha256"] == hashlib.sha256(wenv.plan.read_bytes()).hexdigest()
    assert (
        impl["plan_review"] == _REVIEW
        and impl["unresolved"] == []
        and c["blocked_question"] is None
    )
    code, err, c = pf_run(wenv, capsys, "pf-none", ledger=False)
    assert code == 0, err
    impl = c["implement"]
    assert (
        c["worker_status"] == "succeeded"
        and impl["preflight"] == "ready-gate-not-checked"
    )
    assert impl["plan_review"] is None and c["report_path"] is None
    assert list(impl) == [*PF_KEYS, "preflight_note"]
    note = impl["preflight_note"]
    assert (
        "not permission to build" in note
        and "--plan-review" in note
        and "--waive-plan-review" in note
    )
    # nothing but the two report directories and their contracts: no ledger, ref or folder
    assert _tree(wenv.repo) - before == {
        ".dev/stories/1/pf-rep", ".dev/stories/1/pf-rep/return-contract.yaml",
        ".dev/stories/1/pf-none", ".dev/stories/1/pf-none/return-contract.yaml",
    }  # fmt: skip
    assert not wenv.led.exists() and before - _tree(wenv.repo) == set()


def test_preflight_waived_is_partial_with_the_one_waiver_line(capsys, wenv):
    code, err, c = pf_run(wenv, capsys, "pf-w", ledger=False, command=_PF_WAIVE_CMD)
    assert code == 0, err
    impl = c["implement"]
    assert (
        c["worker_status"] == "partial"
        and c["reason"] is None
        and impl["preflight"] == "ready-gate-waived"
    )
    assert impl["plan_review"] == {
        "waived": True,
        "report": None,
        "spec12": None,
        "review": None,
    }
    assert impl["unresolved"] == [ur.WAIVED_LINE] and "preflight_note" not in impl
    assert list(impl) == PF_KEYS and c["report_path"] is None


def test_preflight_reads_a_ledger_without_changing_it(capsys, wenv):
    wenv.ledger(l_start(1), l_done(1))
    raw = wenv.led.read_bytes()
    before = _tree(wenv.repo)
    code, err, c = pf_run(wenv, capsys, "pf-led")
    assert code == 0, err
    impl = c["implement"]
    assert (c["worker_status"], impl["tasks_complete"], impl["preflight"]) == (
        "succeeded",
        1,
        "ready-gate-not-checked",
    )
    assert (c["report_path"], c["artifacts"]) == (None, [])  # nothing is produced
    assert impl["ledger_path"] == str(wenv.led)  # the ledger it read
    assert wenv.led.read_bytes() == raw
    assert _tree(wenv.repo) - before == {
        ".dev/stories/1/pf-led",
        ".dev/stories/1/pf-led/return-contract.yaml",
    }


def test_preflight_ignores_executor_extras_for_a_ready_plan(capsys, wenv):
    extra = [
        "--unresolved-json",
        str(wenv.json_file("u.json", ["something the executor invented"])),
    ]
    code, err, c = pf_run(wenv, capsys, "pf-x", ledger=False, extra=extra)
    assert code == 0, err
    assert c["worker_status"] == "succeeded" and c["implement"]["unresolved"] == []


def test_preflight_runs_a_final_review_or_archive_never(capsys, wenv):
    for kw in ({"final": "pass"}, {"archive": "archived"}):
        code, err, c = pf_run(wenv, capsys, "pf-n", ledger=False, **kw)
        assert code == 2 and "plan-only" in err and c is None
        assert not (wenv.repo / ".dev/stories/1/pf-n").exists()


# the refusals a preflight meets keep the status and reason of the real run
_SAME = [
    ("no-ac", "E-NO-AC", [], False, "failed"),
    ("no-tasks", "E-NO-TASKS", [], False, "failed"),
    ("skip-final", "E-ARCHIVE-BLOCKED", [], False, "failed"),
    (
        "plan-changed-gate",
        "E-PLAN-NOT-REVIEWED",
        ["--reason", "plan-changed"],
        False,
        "failed",
    ),
    ("tampered", "E-PLAN-NOT-REVIEWED", ["--reason", "tampered"], False, "failed"),
    ("fail-1", "E-PLAN-NOT-REVIEWED", ["--reason", "fail-review-1"], True, "blocked"),
    ("fail-3", "E-PLAN-NOT-REVIEWED", ["--reason", "fail-review-3"], True, "blocked"),
    ("fail-4", "E-PLAN-NOT-REVIEWED", ["--reason", "fail-review-4"], True, "blocked"),
    ("managed-invalid", "E-MANAGED-INVALID", [], False, "failed"),
    ("source-missing", "E-SOURCE-MISSING", [], False, "failed"),
]


@pytest.mark.parametrize("case", _SAME, ids=[c[0] for c in _SAME])
def test_preflight_refusals_equal_the_real_runs(capsys, wenv, case):
    name, stop, extra, ask, status = case
    real = pf_run(
        wenv,
        capsys,
        f"real-{name}",
        stop,
        plan_only=False,
        extra=extra,
        question=ask,
        ledger=False,
    )
    pre = pf_run(
        wenv, capsys, f"pre-{name}", stop, extra=extra, question=ask, ledger=False
    )
    assert real[0] == pre[0] == 0, (real[1], pre[1])
    r, p = real[2], pre[2]
    assert p["worker_status"] == r["worker_status"] == status
    assert (p["reason"], p["blocked_question"]) == (r["reason"], r["blocked_question"])
    assert (p["report_path"], p["artifacts"]) == (None, [])
    ri, pi = r["implement"], p["implement"]
    assert list(ri) == UI07_KEYS and list(pi) == PF_KEYS
    assert (pi["plan_only"], pi["preflight"]) == (True, None)  # nothing is ready
    for key in UI07_KEYS:
        if key not in ("ledger_path",):
            assert pi[key] == ri[key], key


def test_preflight_an_unusable_report_directory_is_the_check_dirs_refusal(capsys, wenv):
    code, _, c = pf_run(wenv, capsys, "pf-1", ledger=False)
    assert code == 0 and c is not None
    code, out = check(capsys, wenv.repo, wenv.repo / ".dev/stories/1/pf-1")
    assert (
        code == 2 and "return-contract.yaml" in out
    )  # the same refusal as for a real run
    again = wenv.repo / ".dev/stories/1/pf-1/return-contract.yaml"
    raw = again.read_bytes()
    code, err, _ = pf_run(wenv, capsys, "pf-1", ledger=False)
    assert code == 2 and "already exists" in err and again.read_bytes() == raw


@pytest.mark.parametrize(
    "name, stop, status",
    [
        ("force", "E-NO-RULING", "blocked"),
        ("legacy", "E-LEGACY", "failed"),
        ("nosrc", "E-NO-SOURCE", "failed"),
    ],
)
def test_preflight_a_pre_plan_refusal_writes_the_real_runs_record(
    capsys, wenv, name, stop, status
):
    kw = dict(
        ledger=False,
        plan=False,
        total=None,
        mode=False,
        final=None,
        archive=None,
        question=False,
    )
    real = pf_run(wenv, capsys, f"real-{name}", stop, plan_only=False, **kw)
    pre = pf_run(wenv, capsys, f"pre-{name}", stop, **kw)
    assert real[0] == pre[0] == 0, (real[1], pre[1])
    r, p = real[2], pre[2]
    assert p["worker_status"] == status
    assert {k: v for k, v in p.items() if k != "implement"} == {
        k: v for k, v in r.items() if k != "implement"
    }
    assert {
        k: v for k, v in p["implement"].items() if k not in ("plan_only", "preflight")
    } == r["implement"]
    assert list(p["implement"]) == PF_KEYS and list(r["implement"]) == UI07_KEYS
    assert (p["implement"]["plan_only"], p["implement"]["preflight"]) == (True, None)
    assert (p["implement"]["plan_path"], p["implement"]["tasks_total"]) == (None, 0)


# rows P and H of the resume table, row B at k = 5 and a ladder that goes on (F5, MF-3)
_ROW_P = [l_start(1), l_done(1), l_start(2), l_done(2, "missing", "blocked")]
_RETRY5 = [
    f"T2: retry n=5 step=open checkpoint={SHA40} tier=unknown",
    "T2: retry n=5 step=review",
]
_BLOCKED2 = l_done(2, "missing", "blocked")
_OP_REVIEW = "operator-review-not-run"
_PF_BLOCKED = [
    ("row-p", _ROW_P, _OP_REVIEW),
    ("row-h", _HALTED, _OP_REVIEW),
    ("row-h-ineligible-ruling", _RULING_AFTER_HALT, _OP_REVIEW),
    ("row-h-after-operator-review", [*_HALTED, _BLOCKED2], _OP_REVIEW),
    ("row-b-k5", [*_ROW_P, *_RETRY5, _BLOCKED2], "ladder-end"),
    ("row-b-k5-ineligible-ruling", [*_ROW_P, *_RETRY5, _BLOCKED2, "T2: Ruling: accept — AC1 — low"], "ladder-end"),
]  # fmt: skip


@pytest.mark.parametrize("case", _PF_BLOCKED, ids=[c[0] for c in _PF_BLOCKED])
def test_preflight_blocked_kinds_need_a_question_and_name_the_task(capsys, wenv, case):
    name, lines, halt = case
    wenv.ledger(*lines)
    raw, before = wenv.led.read_bytes(), _tree(wenv.repo)
    code, err, c = pf_run(wenv, capsys, f"pf-{name}", question=False)
    assert code == 2 and "question" in err and c is None  # N3: refused, nothing written
    assert _tree(wenv.repo) == before
    code, err, c = pf_run(wenv, capsys, f"pf-{name}")
    assert code == 0, err
    impl = c["implement"]
    assert (c["worker_status"], c["reason"], impl["stop_code"]) == (
        "blocked",
        "E-HALT-QA",
        "E-HALT-QA",
    )
    assert (impl["halt_reason"], impl["halted_task"], impl["preflight"]) == (
        halt,
        "T2",
        None,
    )
    assert impl["plan_only"] is True and list(impl) == PF_KEYS
    assert c["blocked_question"].startswith("Task T2") and c[
        "blocked_question"
    ].endswith("Next: fix | ruling | resume")
    assert (c["report_path"], c["artifacts"]) == (
        None,
        [],
    ) and wenv.led.read_bytes() == raw
    _, problems = _sweep_check(wenv.rd.parent / f"pf-{name}" / "return-contract.yaml")
    assert problems == ()


@pytest.mark.parametrize("n", [3, 4])
def test_preflight_a_blocked_line_after_a_retry_below_five_is_ready(capsys, wenv, n):
    wenv.ledger(
        *_ROW_P, f"T2: retry n={n} step=open checkpoint={SHA40} tier=unknown",
        f"T2: retry n={n} step=review", _BLOCKED2,
    )  # fmt: skip
    code, err, c = pf_run(wenv, capsys, "pf-b", question=False)
    assert code == 0, err
    assert (
        c["worker_status"] == "succeeded"
        and c["implement"]["preflight"] == "ready-gate-not-checked"
    )
    assert (
        c["implement"]["halt_reason"] is None and c["implement"]["halted_task"] is None
    )


_RULING = "T2: Ruling: accept the gap — AC1 only — low"
_PF_READY = [
    ("eligible-ruling-after-row-p", [*_ROW_P, _RULING]),
    ("eligible-ruling-after-a-halt", [*_HALTED, _RULING]),
    ("retry-step-review-last", [*_ROW_P, f"T2: retry n=3 step=open checkpoint={SHA40} tier=unknown",
                                "T2: retry n=3 step=review"]),
    ("start-line-only", [l_start(1), l_done(1), l_start(2)]),
    ("a-halt-of-an-earlier-start", [l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "budget"),
                                    l_start(1)]),
    ("all-tasks-complete", [*_TWO, l_final()]),
]  # fmt: skip


@pytest.mark.parametrize("case", _PF_READY, ids=[c[0] for c in _PF_READY])
def test_preflight_cases_the_real_run_goes_on_with_are_ready(capsys, wenv, case):
    wenv.ledger(*case[1])
    code, err, c = pf_run(wenv, capsys, "pf-r", question=False)
    assert code == 0, err
    assert (
        c["worker_status"] == "succeeded"
        and c["implement"]["preflight"] == "ready-gate-not-checked"
    )
    assert c["implement"]["halt_reason"] is None and c["blocked_question"] is None


def test_preflight_an_eligible_ruling_keeps_a_ready_result_not_operator_review(
    capsys, wenv
):
    wenv.ledger(*_ROW_P)  # row P without a Ruling is the blocked result
    assert pf_run(wenv, capsys, "pf-no", question=False)[0] == 2
    wenv.ledger(*_ROW_P, _RULING)
    code, err, c = pf_run(wenv, capsys, "pf-yes", question=False)
    assert code == 0, err
    assert c["worker_status"] == "succeeded" and c["implement"]["halt_reason"] is None


def _managed(repo, tmp_path, *lines, source=False):
    env = WEnv(repo, tmp_path, managed=True)
    src = None
    if source:
        src = env.plan.parent / "source.md"
        src.write_text("the source\n", encoding="utf-8")
    env.ledger(pin_line(env.plan, src), *lines)
    return env, src


def test_preflight_a_changed_plan_after_the_first_start_is_e_plan_changed(
    capsys, repo, tmp_path, monkeypatch
):
    monkeypatch.chdir(tmp_path)
    env, _ = _managed(repo, tmp_path, l_start(1))
    env.plan.write_text("an edited plan\n", encoding="utf-8")
    raw = env.led.read_bytes()
    code, err, c = pf_run(env, capsys, "pf-ch", question=False)
    assert code == 0, err
    impl = c["implement"]
    assert (c["worker_status"], c["reason"], impl["stop_code"]) == (
        "failed",
        "E-PLAN-CHANGED",
        "E-PLAN-CHANGED",
    )
    assert (
        impl["preflight"] is None
        and impl["plan_only"] is True
        and env.led.read_bytes() == raw
    )
    assert c["blocked_question"] is None and c["report_path"] is None


def test_preflight_a_changed_source_after_the_first_start_is_e_plan_changed(
    capsys, repo, tmp_path, monkeypatch
):
    monkeypatch.chdir(tmp_path)
    env, src = _managed(repo, tmp_path, l_start(1), source=True)
    code, err, c = pf_run(env, capsys, "pf-same", question=False)
    assert code == 0 and c["worker_status"] == "succeeded", (
        err
    )  # same hashes: nothing stops
    src.write_text("a changed source\n", encoding="utf-8")
    code, err, c = pf_run(env, capsys, "pf-src", question=False)
    assert (
        code == 0 and c["reason"] == "E-PLAN-CHANGED" and c["worker_status"] == "failed"
    ), err


def test_preflight_the_latest_pin_counts(capsys, repo, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    env = WEnv(repo, tmp_path, managed=True)
    env.plan.write_text("an edited plan\n", encoding="utf-8")
    env.ledger(
        PLAN_LINE, pin_line(env.plan), l_start(1)
    )  # re-pinned before the first start
    code, err, c = pf_run(env, capsys, "pf-lp", question=False)
    assert code == 0 and c["worker_status"] == "succeeded", err


def test_preflight_a_differing_pin_before_the_first_start_stops_nothing(
    capsys, repo, tmp_path, monkeypatch
):
    monkeypatch.chdir(tmp_path)
    env = WEnv(repo, tmp_path, managed=True)
    env.ledger()  # header and the PLAN line of other hashes, no start line
    assert PLAN_LINE in env.led.read_text(encoding="utf-8")
    code, err, c = pf_run(env, capsys, "pf-hdr", question=False)
    assert code == 0, err
    assert c["worker_status"] == "succeeded" and c["implement"]["stop_code"] is None
    assert c["implement"]["preflight"] == "ready-gate-not-checked"


def test_preflight_a_legacy_ledger_has_no_pin_to_break(capsys, wenv):
    wenv.ledger(l_start(1))
    code, err, c = pf_run(wenv, capsys, "pf-leg", question=False)
    assert code == 0 and c["worker_status"] == "succeeded", err


def test_preflight_a_corrupt_ledger_is_e_ledger_corrupt_and_stays_unrepaired(
    capsys, wenv
):
    wenv.ledger(raw=ledger_text(l_start(1), l_done(1))[:-9])  # the last line is cut
    raw = wenv.led.read_bytes()
    code, err, c = pf_run(wenv, capsys, "pf-cor", question=False)
    assert code == 0, err
    assert (c["worker_status"], c["reason"]) == ("failed", "E-LEDGER-CORRUPT")
    assert c["implement"]["preflight"] is None and c["implement"]["tasks_complete"] == 0
    assert wenv.led.read_bytes() == raw


def test_preflight_an_archived_plan_is_succeeded_whatever_the_old_ledger_says(
    capsys, repo, tmp_path, monkeypatch
):
    monkeypatch.chdir(tmp_path)
    env, _ = _managed(repo, tmp_path, *_TWO, l_final(), "ARCHIVE: start x")
    env.plan.write_text(
        "edited after the archive\n", encoding="utf-8"
    )  # no E-PLAN-CHANGED
    code, err, c = pf_run(env, capsys, "pf-arc", archive="already-archived", question=False,
                          review=_REVIEW)  # fmt: skip
    assert code == 0, err
    impl = c["implement"]
    assert (c["worker_status"], impl["archive"], impl["preflight"]) == (
        "succeeded",
        "already-archived",
        "ready",
    )
    assert (
        impl["tasks_total"] == 2
        and impl["tasks_complete"] == 2
        and c["report_path"] is None
    )
    # the same ledger with a halt is still not asked about once the archive helper has answered
    env.ledger(pin_line(env.plan), *_HALTED)
    code, err, c = pf_run(
        env, capsys, "pf-arc2", archive="already-archived", question=False
    )
    assert code == 0 and c["worker_status"] == "succeeded", err


def test_preflight_a_waiver_with_a_report_json_is_refused_like_the_real_run(
    capsys, wenv
):
    code, err, c = pf_run(
        wenv, capsys, "pf-wr", ledger=False, command=_PF_WAIVE_CMD, review=_REVIEW
    )
    assert code == 2 and "waive" in err and c is None


def test_preflight_a_waiver_conflict_is_failed_like_the_real_run(capsys, wenv):
    cmd = "/sc:implement --unattended --plan-only --waive-plan-review --plan-review r.md --report-dir r p.md"
    code, err, c = pf_run(wenv, capsys, "pf-wc", "E-PLAN-NOT-REVIEWED", ledger=False, command=cmd,
                          extra=["--reason", "waiver-conflict"], question=False)  # fmt: skip
    assert code == 0, err
    assert (c["worker_status"], c["reason"]) == (
        "failed",
        "E-PLAN-NOT-REVIEWED reason=waiver-conflict",
    )
    assert c["implement"]["preflight"] is None and c["implement"]["plan_only"] is True


def test_a_real_contract_has_no_preflight_key(capsys, wenv):
    wenv.ledger(*_TWO)
    assert wenv.run(capsys, "none", final="skipped")[0] == 0
    assert list(wenv.contract()["implement"]) == UI07_KEYS  # MF-8


def test_preflight_write_changes_no_ledger_ref_or_folder_in_a_repository(
    capsys, tmp_path, monkeypatch
):
    root = tmp_path / "real"
    (root / ".dev/stories/1").mkdir(parents=True)
    subprocess.run(
        ["git", "init", "-q", str(root)], check=True, env={**os.environ, **_GIT_ENV}
    )
    plan_file = root / ".dev/stories/1/plan.md"
    plan_file.write_text(_PLAN_TEXT, encoding="utf-8")
    monkeypatch.chdir(root)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "fixture")
    head, refs = _git(root, "rev-parse", "HEAD"), _git(root, "for-each-ref")
    before = set(_git(root, "status", "--porcelain", "-uall").splitlines())
    rd = root / ".dev/stories/1/impl-pf"
    argv = [
        "write", "--report-dir", str(rd), "--root", str(root), "--plan", str(plan_file),
        "--tasks-total", "2", "--mode", "legacy-file", "--final-review", "n/a", "--archive", "n/a",
        "--stop", "none", "--command", _PF_CMD, "--plan-only",
    ]  # fmt: skip
    assert ur.main(argv) == 0, capsys.readouterr().err
    capsys.readouterr()
    assert (
        _git(root, "rev-parse", "HEAD") == head and _git(root, "for-each-ref") == refs
    )
    assert _git(root, "diff", "--cached", "--name-only") == ""
    assert set(_git(root, "status", "--porcelain", "-uall").splitlines()) - before == {
        "?? .dev/stories/1/impl-pf/return-contract.yaml"
    }
    assert not (root / ".dev/implement").exists()


# --- script hygiene --------------------------------------------------------------
_ALLOWED_IMPORTS = {
    "__future__", "argparse", "copy", "json", "os", "pathlib", "sys",
    "hashlib", "importlib", "re", "subprocess", "tempfile",
}  # fmt: skip


def _imports(tree: ast.AST) -> set[str]:
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            found.add((node.module or "").split(".")[0])
    return found


def test_script_imports_only_the_standard_library():
    assert _ALLOWED_IMPORTS <= sys.stdlib_module_names
    assert _imports(ast.parse(_SCRIPT.read_text(encoding="utf-8"))) <= _ALLOWED_IMPORTS


_WRITE_VERB = re.compile(  # the audit pattern of tests/skills/test_worker_contract.py
    r"\b(?:git(?:\s+-C\s+\S+)?\s+(?:add|commit|push|merge|stash|update-ref|worktree\s+(?:add|remove))"
    r"|gh\s+(?:pr|api))(?![\w-])"
)


def test_script_has_no_git_or_gh_call_and_no_write_verb_phrase():
    text = _SCRIPT.read_text(encoding="utf-8")
    assert not _WRITE_VERB.search(text)
    assert not re.search(r"\bgh\b", text)
    # "git" appears only as the directory name .git
    assert not re.search(r"(?<![.\w])git\b", text)
    assert not re.search(r"os\.system|os\.popen|\bPopen\b", text)


def test_script_docstring_lists_subcommands_and_the_run_form():
    doc = ast.get_docstring(ast.parse(_SCRIPT.read_text(encoding="utf-8")))
    assert (
        'uv run --no-project python "<skill base>/scripts/unattended_report.py"' in doc
    )
    for name in ("parse", "check-dir", "gate", "write"):
        assert f"  {name} " in doc or f"  {name}\n" in doc
    assert "exit" in doc.lower()


def test_a_waiver_after_the_source_path_survives_the_archive_move(
    tmp_path, monkeypatch
):
    """Issue 1781: write runs after the package moved from to-do/ to done/."""
    monkeypatch.chdir(tmp_path)
    old = ".dev/tasks/to-do/TASK-X/TASK-X.md"
    moved = tmp_path / ".dev/tasks/done/TASK-X/TASK-X.md"
    moved.parent.mkdir(parents=True)
    moved.write_text("x", encoding="utf-8")
    start = "/sc:implement --unattended --report-dir .dev/r"
    assert ur.command_waives(f"{start} {old} --waive-plan-review") is True
    assert ur.command_waives(f"{start} {old} stray --waive-plan-review") is False
    missing = ".dev/tasks/to-do/TASK-Y/TASK-Y.md"
    assert ur.command_waives(f"{start} {missing} --waive-plan-review") is False
    other = tmp_path / "docs/subtasks/done/p.md"
    other.parent.mkdir(parents=True)
    other.write_text("x", encoding="utf-8")
    assert (
        ur.command_waives(f"{start} docs/subtasks/to-do/p.md --waive-plan-review")
        is False
    )
    # parse itself is unchanged: a path that no longer exists is text
    assert (
        ur.parse_line(f"--unattended {old} --waive-plan-review")[0]["waive_plan_review"]
        is False
    )


@pytest.mark.parametrize("where", ["outside", ".dev/tasks/x"])
def test_write_applies_the_report_directory_rules(capsys, wenv, where):
    """Issue 1781: write must not create a directory check-dir refuses."""
    wenv.ledger()
    bad = wenv.repo / where
    argv = wenv.argv()
    argv[argv.index("--report-dir") + 1] = str(bad)
    assert ur.main(argv) == 2
    assert "not usable" in capsys.readouterr().err
    assert not bad.exists()


def test_gate_refuses_an_old_pass_report_with_a_fail_in_its_history():
    """Issue 1037: a version 1 PASS that followed a FAIL closed its blocker on a label."""
    repo = Path(__file__).resolve().parents[2]
    old = repo / "tests/skills/fixtures/stoprule/v1/fail-history-pass"
    script = (
        repo
        / "src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py"
    )
    result = ur.gate(
        str(old / "report.md"), str(old / "spec.md"), stoprule_script=str(script)
    )
    assert result["ok"] is False and result["check_exit"] == 6, result
