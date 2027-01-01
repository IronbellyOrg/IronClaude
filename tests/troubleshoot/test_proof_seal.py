"""The owed-proof list of a diagnosis report is protected in code (issue 1261).

``proof_seal.py`` seals each published report; an edit of the report is then
refused. These tests run the script on reports built in a temporary folder.
"""

from __future__ import annotations

import hashlib
import json
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.evidence.cli import evidence_group

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-troubleshoot-protocol"
SCRIPT = SKILL / "scripts" / "proof_seal.py"
TEMPLATE = (SKILL / "refs" / "report-template.md").read_text(encoding="utf-8")
HEADING = next(
    line for line in TEMPLATE.splitlines() if line.startswith("**Open repair proof** (")
)
FIXED = next(
    line
    for line in TEMPLATE.splitlines()
    if line.startswith("Any planned or hand-applied repair carries each item")
)
ID = "HC1-1-20261230T050000Z"
OTHER = "HC3-1-20261230T050000Z"


def run(*args: object) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True
    )


def item(
    item_id: str = ID,
    gate: str = "HC1",
    command: str = "uv run pytest tests/test_x.py",
    expected: str = "1 passed",
    without: str = "not taken",
    with_: str = "none",
    reason: str = "none",
) -> str:
    return (
        f"- {item_id} | gate: {gate} | command or review: {command}"
        " | real boundary: the parser\n"
        "  - expected without the repair: the test fails\n"
        f"  - expected with the repair: {expected}\n"
        f"  - output without the repair: {without}\n"
        f"  - output with the repair: {with_}\n"
        f"  - substitute reason: {reason}\n"
    )


def report(
    body: str | None = None,
    gate: str = "PENDING",
    verdict: str = "advisory",
    heading: str = HEADING,
) -> str:
    """A report; ``body=""`` leaves the proof section out."""
    body = item() if body is None else body
    text = (
        "# Troubleshoot report\n\n**Status**: success\n\n"
        f"## Pipeline Hardening Closure\n\n**Closure verdict**: {verdict}\n\n"
        f"- **HC1 Runtime-Entrypoint Verification**: {gate} — checked\n"
    )
    if body:
        text += f"\n{heading}\n\n{FIXED}\n\n{body}"
    return text


def write(folder: Path, text: str, name: str = "REPORT.md") -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_text(text, encoding="utf-8")
    return path


def ledger(path: Path) -> Path:
    return path.parent / "proof-seal.jsonl"


def seal(path: Path) -> str:
    done = run("seal", "--report", path)
    assert done.returncode == 0, done.stderr
    assert done.stdout.startswith("seal: ")
    return done.stdout.split()[1]


@pytest.fixture
def sealed(tmp_path: Path) -> Path:
    path = write(tmp_path, report())
    seal(path)
    return path


def records(path: Path) -> list[dict]:
    return [json.loads(x) for x in ledger(path).read_text().splitlines()]


# ---------------------------------------------------------------------------
# seal
# ---------------------------------------------------------------------------


def test_seal_on_the_draft_then_publish_and_list(tmp_path: Path) -> None:
    draft = write(tmp_path, report(), "REPORT.md.draft")
    link = seal(draft)
    assert [r["k"] for r in records(draft)] == ["proof-seal", "chain"]
    published = draft.rename(tmp_path / "REPORT.md")
    done = run("list", "--report", published)
    assert done.returncode == 0, done.stderr
    assert done.stdout == f"seal: {link}\n{item()}"


def test_seal_without_a_section_and_no_pending_gate_owes_nothing(
    tmp_path: Path,
) -> None:
    path = write(tmp_path, report("", gate="PASS", verdict="pass"))
    link = seal(path)
    assert run("list", "--report", path).stdout == f"seal: {link}\n"


@pytest.mark.parametrize("tail", ["", ":", HEADING[len("**Open repair proof**") :]])
def test_seal_accepts_the_template_heading_and_fixed_text(
    tmp_path: Path, tail: str
) -> None:
    after = "\nWrite the single word `none` here instead when no item is open.\n"
    seal(
        write(tmp_path, report(item() + after, heading="**Open repair proof**" + tail))
    )


def test_seal_accepts_none_when_no_gate_is_pending(tmp_path: Path) -> None:
    seal(write(tmp_path, report("none\n", gate="PASS")))


REFUSED_REPORTS = {
    "text that is not the shape": report(item() + "please also run this\n"),
    "second section": report(item() + f"\n{HEADING}\n\nnone\n"),
    "other text in the heading": report(heading="**Open repair proof**: none"),
    "empty section": report("\n"),
    "none beside a record": report("none\n" + item()),
    "missing field line": report(item().replace("  - substitute reason: none\n", "")),
    "bad id": report(item("HC1-1-20261230T050000Zx")),
    "repeated id": report(item() + item()),
    "prefix differs from gate": report(item(OTHER)),
    "gate PASS": report(gate="PASS"),
    "gate N/A": report(gate="N/A"),
    "verdict pass": report(verdict="pass"),
    "none while pending": report("none\n"),
    "no section while pending": report(""),
    "refused line": report("refused: earlier list not copied\n"),
    "other fields for a sealed id": report(item(command="true")),
    "bold PASS": report(gate="**PASS**"),
    "backtick N/A": report(gate="`N/A`"),
    "backtick verdict": report(verdict="`pass`"),
    "bold verdict": report(verdict="**pass**"),
    "bold PENDING with none": report("none\n", gate="**PENDING**"),
    "unreadable gate value": report(gate="✅ passed"),
    "unreadable verdict": report(verdict="looks fine"),
    "plain gate line": report().replace(
        "- **HC1 Runtime-Entrypoint Verification**: PENDING — checked",
        "- HC1: PASS: checked",
    ),
    "status before the colon": report().replace(
        "- **HC1 Runtime-Entrypoint Verification**: PENDING — checked",
        "- HC1 PASS: checked",
    ),
}


@pytest.mark.parametrize("name", list(REFUSED_REPORTS))
def test_seal_refuses_and_writes_nothing(sealed: Path, name: str) -> None:
    before = ledger(sealed).read_bytes()
    sealed.write_text(REFUSED_REPORTS[name], encoding="utf-8")
    done = run("seal", "--report", sealed)
    assert done.returncode == 5, done.stdout + done.stderr
    assert ledger(sealed).read_bytes() == before


HEAD = "- **HC1 Runtime-Entrypoint Verification**:"
GATE_LINE = f"{HEAD} PENDING — checked"


def with_line(line: str, **kwargs: str) -> str:
    """A report whose HC1 gate line is replaced by ``line``."""
    text = report(**kwargs)
    assert f"{HEAD} {kwargs.get('gate', 'PENDING')} — checked" in text
    return text.replace(f"{HEAD} {kwargs.get('gate', 'PENDING')} — checked", line)


NOT_OWING = [
    *(
        f"{HEAD} {value} — checked"
        for value in (
            "pass (was PENDING)",
            "Pass, later PENDING",
            "n/a, run PENDING",
            "N / A",
            "**pass**",
            "✅ Pass",
            "PENDING → PASS",
            "~~PENDING~~ pass",
            "<!-- PENDING --> pass",
            "~~PENDING~~",
            "passed",
            "PASS → PENDING",
            "looks good",
            "<PASS|FAIL|N/A|PENDING>",
        )
    ),
    HEAD,
    "- **HC1 anything**: PASS",
    "- **HC1:** PASS",
    "- **HC1 PENDING**: PASS",
    "  - **HC1 Runtime-Entrypoint Verification**: PASS",
    "- HC1 Runtime-Entrypoint Verification: PASS",
    "1. HC1: N/A",
    "- [x] HC1: PASS",
    "HC1 — PASS",
    "- HC1 pass: x",
    "- HC1 passed",
    "- HC1: Pass: x",
    "| HC1 | pass |",
    "- HC1, HC3: N/A",
    f"{GATE_LINE}\n- HC1: PASS",
]


@pytest.mark.parametrize("line", NOT_OWING)
def test_seal_refuses_a_listed_gate_that_does_not_read_owing(
    tmp_path: Path, line: str
) -> None:
    path = write(tmp_path, with_line(line))
    done = run("seal", "--report", path)
    assert done.returncode == 5, done.stdout + done.stderr
    assert "a HC1 line does not read PENDING or FAIL" in done.stderr
    assert not ledger(path).exists()


def test_seal_reads_gate_lines_above_the_closure_heading(tmp_path: Path) -> None:
    heading = "## Pipeline Hardening Closure"
    path = write(tmp_path, report().replace(heading, f"- HC1: PASS\n\n{heading}"))
    done = run("seal", "--report", path)
    assert done.returncode == 5
    assert "a HC1 line does not read PENDING or FAIL" in done.stderr


VERDICT = "**Closure verdict**:"


@pytest.mark.parametrize(
    "line",
    [
        f"{VERDICT} Pass",
        f"{VERDICT} **PASS**",
        f"{VERDICT} advisory → pass",
        f"{VERDICT} looks fine",
        "**Closure verdict** — pass",
        "**Closure verdict (run-level)**: pass",
    ],
)
def test_seal_refuses_a_passing_verdict_while_owed(tmp_path: Path, line: str) -> None:
    text = report().replace(f"{VERDICT} advisory", line)
    done = run("seal", "--report", write(tmp_path, text))
    assert done.returncode == 5, done.stdout + done.stderr
    assert "the closure verdict must read" in done.stderr


@pytest.mark.parametrize(
    "value",
    ["blocked (pass needs the repair)", "advisory — cannot pass until the run"],
)
def test_seal_accepts_a_verdict_that_only_mentions_pass(
    tmp_path: Path, value: str
) -> None:
    seal(write(tmp_path, report(verdict=value)))


OWING_LINES = [
    *(
        f"{HEAD} {value} — checked"
        for value in (
            "PENDING — the run must pass once the repair is built",
            "**pending**",
            "⏳ PENDING",
            "PENDING — the run after the repair must PASS",
            "PENDING — waiver N/A; run owed",
            "FAIL (a PASS needs the repair)",
            "PENDING ~~PASS~~",
        )
    ),
    "- HC1 FAIL: ./card.md records it",
    "- HC1: FAIL: real witness",
    "- HC1 Runtime-Entrypoint Verification: FAIL for repair closure; no witness",
    "- HC5 waiver: latched",
    "",
]


@pytest.mark.parametrize("line", OWING_LINES)
def test_seal_accepts_a_listed_gate_that_reads_owing(tmp_path: Path, line: str) -> None:
    seal(write(tmp_path, with_line(line)))


@pytest.mark.parametrize(
    "line",
    [
        "1. HC1 current-code run: `x` gave 1 failed",
        "- HC1 current-code run: `x` gave 1 failed",
        "1. HC1 current-code run: PASS",
        "- HC1 control run: pass, so the probe works",
        "- HC1 PASS criteria: one failing run",
        "- **HC1 card**: ./card.md",
        "- HC0, HC2: PASS",
    ],
)
def test_seal_accepts_other_lines_beside_the_gate_line(
    tmp_path: Path, line: str
) -> None:
    seal(write(tmp_path, with_line(f"{GATE_LINE}\n{line}")))


def test_seal_accepts_a_note_under_a_listed_waiver_gate(tmp_path: Path) -> None:
    body = item("HC5-1-20261230T050000Z", gate="HC5")
    seal(write(tmp_path, with_line("- **HC5 waiver**: latched", body=body)))


@pytest.mark.parametrize(
    "line", [f"{HEAD} still PENDING — checked", "- HC1: PENDING", "- HC3: pending"]
)
def test_seal_refuses_a_pending_line_when_nothing_is_listed(
    tmp_path: Path, line: str
) -> None:
    text = with_line(line, body="none\n", gate="PASS")
    done = run("seal", "--report", write(tmp_path, text))
    assert done.returncode == 5, done.stdout + done.stderr
    assert "the report lists no owed item" in done.stderr


@pytest.mark.parametrize(
    "line",
    [
        "- HC5 waiver: latched",
        "HC0 not run — applicability unassessed",
        "- HC1: N/A at diagnosis time. Re-evaluated: PASS",
    ],
)
def test_seal_accepts_other_wording_when_nothing_is_listed(
    tmp_path: Path, line: str
) -> None:
    seal(write(tmp_path, with_line(line, body="none\n", gate="PASS")))


def test_gate_of_an_item_only_an_earlier_record_holds_does_not_refuse(
    sealed: Path,
) -> None:
    sealed.write_text(report("none\n", gate="PASS", verdict="pass"), encoding="utf-8")
    seal(sealed)


def test_a_refused_record_is_permanent(sealed: Path) -> None:
    assert run("seal", "--refused", "--report", sealed).returncode == 0
    before = ledger(sealed).read_bytes()
    assert run("seal", "--refused", "--report", sealed).returncode == 0
    for text in (report(), report("", gate="PASS")):
        sealed.write_text(text, encoding="utf-8")
        assert run("seal", "--report", sealed).returncode == 5
        assert run("list", "--report", sealed).returncode == 5
    assert ledger(sealed).read_bytes() == before


@pytest.mark.parametrize("damage", ["edited record", "record after the last link"])
def test_a_broken_chain_is_refused_and_left_alone(sealed: Path, damage: str) -> None:
    lines = ledger(sealed).read_text().splitlines()
    if damage == "edited record":
        lines[0] = lines[0].replace("tests/test_x.py", "tests/test_y.py")
    else:
        lines.append(lines[0])
    ledger(sealed).write_text("\n".join(lines) + "\n", encoding="utf-8")
    before = ledger(sealed).read_bytes()
    for args in (("seal",), ("seal", "--refused"), ("list",)):
        assert run(*args, "--report", sealed).returncode == 6, args
    assert ledger(sealed).read_bytes() == before


def test_a_record_of_another_kind_is_refused(sealed: Path) -> None:
    with ledger(sealed).open("a") as handle:
        handle.write('{"k": "claim"}\n')
    assert run("list", "--report", sealed).returncode == 6


# ---------------------------------------------------------------------------
# list
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "content",
    [
        None,
        "",
        json.dumps({"k": "chain", "sha256": hashlib.sha256(b"").hexdigest()}) + "\n",
    ],
    ids=["no ledger", "empty ledger", "no seal record"],
)
def test_list_needs_a_seal(tmp_path: Path, content: str | None) -> None:
    path = write(tmp_path, report())
    if content is not None:
        ledger(path).write_text(content, encoding="utf-8")
    done = run("list", "--report", path)
    assert done.returncode == 5, done.stdout + done.stderr


EDITED_REPORTS = {
    "list emptied": report("none\n"),
    "section removed": report(""),
    "gate turned to PASS": report(gate="PASS"),
    "list emptied and gate turned": report("none\n", gate="PASS", verdict="pass"),
    "command edited": report(item(command="true")),
    "expected result edited": report(item(expected="anything")),
}


@pytest.mark.parametrize("name", list(EDITED_REPORTS))
def test_list_refuses_an_edited_report(sealed: Path, name: str) -> None:
    sealed.write_text(EDITED_REPORTS[name], encoding="utf-8")
    done = run("list", "--report", sealed)
    assert done.returncode == 6, done.stdout + done.stderr
    assert done.stdout == ""


def test_list_prints_the_sealed_verifier_lines(sealed: Path) -> None:
    sealed.write_text(
        report(item(without="/tmp/a/proof/x-without.md", with_="/tmp/b", reason="ok")),
        encoding="utf-8",
    )
    done = run("list", "--report", sealed)
    assert done.returncode == 0, done.stderr
    assert done.stdout.endswith(item())


def test_an_emptied_report_sealed_again_keeps_the_item(sealed: Path) -> None:
    sealed.write_text(report("none\n", gate="FAIL"), encoding="utf-8")
    seal(sealed)
    done = run("list", "--report", sealed)
    assert done.returncode == 0, done.stderr
    assert done.stdout.endswith(item())


def test_list_checks_the_pin(sealed: Path) -> None:
    link = records(sealed)[-1]["sha256"]
    assert run("list", "--report", sealed, "--pin", link).returncode == 0
    assert run("list", "--report", sealed, "--pin", "0" * 64).returncode == 6


def test_the_script_uses_the_id_form_of_the_contract() -> None:
    contract = (SKILL / "refs" / "hardening-output-contract.md").read_text("utf-8")
    form = next(
        line.split('r"', 1)[1].rsplit('"', 1)[0]
        for line in SCRIPT.read_text("utf-8").splitlines()
        if line.startswith("ID_FORM = ")
    )
    assert f"`{form}`" in contract


# ---------------------------------------------------------------------------
# check
# ---------------------------------------------------------------------------


def summary(code: str = "0", result: str = "pass", body: str = "output\n") -> str:
    """A captured summary as ``superclaude evidence capture`` writes its header."""
    return (
        "argv: uv run pytest tests/test_x.py\n"
        f"exit code: {code}\n"
        f"result: {result}\n"
        "complete: yes\n"
        "summary: kind=command kept=1 of=1 truncated=no\n"
        "raw: .dev/evidence/x/y.log sha256=0 bytes=1 lines=1 redactions=0\n"
        f"{body}"
    )


def outputs(folder: Path, item_id: str = ID, without=True, with_=True) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    if without:
        (folder / f"{item_id}-without.md").write_text(summary("1", "fail"))
    if with_:
        (folder / f"{item_id}-with.md").write_text(summary())


def check(path: Path, *extra: object) -> subprocess.CompletedProcess:
    link = records(path)[-1]["sha256"]
    return run(
        "check", "--report", path, "--proof-dir", path.parent / "proof",
        "--pin", link, *extra,
    )  # fmt: skip


def test_check_passes_with_both_outputs(sealed: Path) -> None:
    outputs(sealed.parent / "proof")
    done = check(sealed)
    assert done.returncode == 0, done.stdout + done.stderr
    assert done.stdout == "proof complete: 1 item(s)\n"


def test_check_passes_when_nothing_is_owed(tmp_path: Path) -> None:
    path = write(tmp_path, report("none\n", gate="PASS"))
    seal(path)
    assert check(path).returncode == 0


BAD_OUTPUTS = {
    "without missing": ("without", None),
    "with missing": ("with", None),
    "without holds no header": ("without", "the test failed\n"),
    "with holds no header": ("with", "exit code: 0\nresult: pass\n"),
    "with fails on exit 0": ("with", summary("0", "fail")),
    "with exits 1": ("with", summary("1", "pass")),
    "copy of a failed run": ("with", summary(body=summary("1", "fail"))),
    "without never ran": ("without", summary("none", "not-run")),
    "without not run": ("without", summary("5", "not-run")),
    "without interrupted": ("without", summary("1", "interrupted")),
    "copy of an interrupted run": (
        "without",
        summary(body=summary("none", "interrupted")),
    ),
    "copy without the original's header": (
        "with",
        summary().replace("uv run pytest tests/test_x.py", "cat -- notes.txt"),
    ),
    "cut copy of a copy": (
        "without",
        summary(body=summary()).replace("uv run pytest tests/test_x.py", "cat -- a.md"),
    ),
}


@pytest.mark.parametrize("name", list(BAD_OUTPUTS))
def test_check_names_the_item_whose_output_does_not_count(
    sealed: Path, name: str
) -> None:
    proof = sealed.parent / "proof"
    outputs(proof)
    which, content = BAD_OUTPUTS[name]
    path = proof / f"{ID}-{which}.md"
    if content is None:
        path.unlink()
    else:
        path.write_text(content)
    done = check(sealed)
    assert done.returncode == 4, done.stdout + done.stderr
    assert done.stdout.startswith(f"unverified: {ID} (")


def test_check_refuses_a_linked_output(sealed: Path, tmp_path: Path) -> None:
    proof = sealed.parent / "proof"
    outputs(proof, with_=False)
    target = tmp_path / "real.md"
    target.write_text(summary())
    (proof / f"{ID}-with.md").symlink_to(target)
    assert check(sealed).returncode == 4


def test_check_never_opens_a_path_written_in_the_report(
    sealed: Path, tmp_path: Path
) -> None:
    outputs(tmp_path / "elsewhere")
    sealed.write_text(
        report(
            item(
                without=str(tmp_path / "elsewhere" / f"{ID}-without.md"),
                with_=str(tmp_path / "elsewhere" / f"{ID}-with.md"),
            )
        ),
        encoding="utf-8",
    )
    assert check(sealed).returncode == 4


def test_with_output_counts_only_in_the_last_proof_folder(
    sealed: Path, tmp_path: Path
) -> None:
    old, new = sealed.parent / "old", sealed.parent / "new"
    link = records(sealed)[-1]["sha256"]
    args = ("check", "--report", sealed, "--pin", link)
    folders = ("--proof-dir", old, "--proof-dir", new)
    outputs(old)
    outputs(new, without=False, with_=False)
    assert run(*args, *folders).returncode == 4
    outputs(new, without=False)
    assert run(*args, *folders).returncode == 0


@pytest.mark.parametrize("name", list(EDITED_REPORTS))
def test_check_refuses_an_edited_report(sealed: Path, name: str) -> None:
    outputs(sealed.parent / "proof")
    sealed.write_text(EDITED_REPORTS[name], encoding="utf-8")
    assert check(sealed).returncode == 6


def test_check_still_demands_an_item_after_a_reseal(sealed: Path) -> None:
    sealed.write_text(report("none\n", gate="FAIL"), encoding="utf-8")
    seal(sealed)
    done = check(sealed)
    assert done.returncode == 4
    assert f"unverified: {ID}" in done.stdout


def test_check_refuses_an_edited_ledger(sealed: Path) -> None:
    outputs(sealed.parent / "proof")
    link = records(sealed)[-1]["sha256"]
    text = ledger(sealed).read_text().replace("test_x.py", "test_y.py")
    ledger(sealed).write_text(text, encoding="utf-8")
    done = run(
        "check", "--report", sealed, "--proof-dir", sealed.parent / "proof",
        "--pin", link,
    )  # fmt: skip
    assert done.returncode == 6


def test_check_refuses_a_ledger_rewritten_without_the_pinned_link(
    sealed: Path,
) -> None:
    pin = records(sealed)[-1]["sha256"]
    ledger(sealed).unlink()
    sealed.write_text(report("none\n", gate="PASS"), encoding="utf-8")
    seal(sealed)
    done = run("check", "--report", sealed, "--proof-dir", sealed.parent, "--pin", pin)
    assert done.returncode == 6


def test_check_needs_a_seal_and_an_anchor(sealed: Path, tmp_path: Path) -> None:
    link = records(sealed)[-1]["sha256"]
    proof = ("--proof-dir", sealed.parent / "proof")
    assert run("check", "--report", sealed, *proof).returncode == 5
    assert run("check", "--report", sealed, "--pin", link).returncode == 5
    assert run("check", "--report", sealed).returncode == 5
    bare = write(tmp_path / "bare", report())
    assert run("check", "--report", bare, *proof, "--pin", link).returncode == 5
    run("seal", "--refused", "--report", sealed)
    assert run("check", "--report", sealed, *proof, "--pin", link).returncode == 5


def test_check_requires_every_report_and_pin_to_match(
    sealed: Path, tmp_path: Path
) -> None:
    other = write(tmp_path / "second", report(item(command="uv run pytest b.py")))
    first, second = records(sealed)[-1]["sha256"], seal(other)
    proof = ("--proof-dir", tmp_path / "proof")
    outputs(tmp_path / "proof")
    args = ("check", "--report", sealed, *proof)
    assert run(*args, "--pin", second).returncode == 6
    assert run(*args, "--pin", first, "--pin", second).returncode == 6
    other.write_text(report(item(OTHER, gate="HC3")), encoding="utf-8")


def test_check_covers_the_items_of_every_report(sealed: Path, tmp_path: Path) -> None:
    text = report(item(OTHER, gate="HC3"), gate="FAIL")
    other = write(tmp_path / "second", text)
    pins = ("--pin", records(sealed)[-1]["sha256"], "--pin", seal(other))
    args = ("check", "--report", sealed, "--report", other, *pins)
    outputs(tmp_path / "proof")
    done = run(*args, "--proof-dir", tmp_path / "proof")
    assert done.returncode == 4
    assert f"unverified: {OTHER}" in done.stdout
    outputs(tmp_path / "proof", OTHER)
    assert run(*args, "--proof-dir", tmp_path / "proof").returncode == 0


# ---------------------------------------------------------------------------
# check --package
# ---------------------------------------------------------------------------

PACKAGE = "TASK-WF-proof-20261230-000000"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def package(tmp_path: Path, seal_line: str, name: str = PACKAGE) -> Path:
    pkg = tmp_path / name
    pkg.mkdir(parents=True)
    (pkg / f"{name}.md").write_text("# plan\n")
    (pkg / "source.md").write_text(f"# Remediation\n\nGoal: fix it\n{seal_line}")
    (pkg / "progress.md").write_text(
        f"# implement ledger — source: ./{name}.md — created: 2026-12-30T00:00:00Z\n"
        f"PLAN: sha256={sha(pkg / f'{name}.md')} "
        f"source_sha256={sha(pkg / 'source.md')}\n",
        encoding="utf-8",
    )
    outputs(pkg / "artifacts")
    return pkg


def check_package(path: Path, pkg: Path) -> subprocess.CompletedProcess:
    return run("check", "--report", path, "--package", pkg)


def test_check_reads_pins_and_outputs_from_the_package(
    sealed: Path, tmp_path: Path
) -> None:
    pkg = package(tmp_path, f"open_proof_seal: {records(sealed)[-1]['sha256']}\n")
    done = check_package(sealed, pkg)
    assert done.returncode == 0, done.stdout + done.stderr


@pytest.mark.parametrize("changed", [f"{PACKAGE}.md", "source.md"])
def test_check_refuses_a_plan_or_source_changed_after_the_pin(
    sealed: Path, tmp_path: Path, changed: str
) -> None:
    pkg = package(tmp_path, f"open_proof_seal: {records(sealed)[-1]['sha256']}\n")
    with (pkg / changed).open("a") as handle:
        handle.write("\n")
    assert check_package(sealed, pkg).returncode == 6


def test_check_refuses_a_rewritten_ledger_after_the_plan_pinned_it(
    sealed: Path, tmp_path: Path
) -> None:
    pkg = package(tmp_path, f"open_proof_seal: {records(sealed)[-1]['sha256']}\n")
    ledger(sealed).unlink()
    sealed.write_text(report("none\n", gate="PASS"), encoding="utf-8")
    seal(sealed)
    assert check_package(sealed, pkg).returncode == 6


def test_check_needs_the_pin_line_and_the_package_files(
    sealed: Path, tmp_path: Path
) -> None:
    pkg = package(tmp_path, "")
    assert check_package(sealed, pkg).returncode == 5
    for name in (f"{PACKAGE}.md", "source.md", "progress.md"):
        kept = (pkg / name).read_bytes()
        (pkg / name).unlink()
        assert check_package(sealed, pkg).returncode == 5, name
        (pkg / name).write_bytes(kept)
    mixed = run("check", "--report", sealed, "--package", pkg, "--proof-dir", tmp_path)
    assert mixed.returncode == 5


# ---------------------------------------------------------------------------
# check against the real capture command
# ---------------------------------------------------------------------------

POLICY = "skills/sc-git-protocol/scripts/vcs_evidence.py"


def test_check_accepts_what_evidence_capture_writes(
    sealed: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The header the script reads is the one the renderer writes, copies included."""
    capture = capture_in_a_temporary_repository(tmp_path, monkeypatch)
    proof = sealed.parent / "proof"
    assert capture("original.md", "false") == 1
    assert capture(str(proof / f"{ID}-without.md"), "cat", "--", "original.md") == 0
    assert capture(str(proof / f"{ID}-with.md"), "true") == 0
    done = check(sealed)
    assert done.returncode == 0, done.stdout + done.stderr
    assert capture(str(proof / f"{ID}-with.md"), "cat", "--", "original.md") == 0
    done = check(sealed)
    assert done.returncode == 4, done.stdout + done.stderr


FAILED_LINES = "for i in $(seq 1500); do echo error: step $i failed; done; exit 1"


@pytest.mark.parametrize("which", ["without", "with"])
def test_check_refuses_a_cut_copy_of_a_long_run(
    sealed: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, which: str
) -> None:
    """A long summary loses its header when it is copied; the copy must not count."""
    capture = capture_in_a_temporary_repository(tmp_path, monkeypatch)
    proof = sealed.parent / "proof"
    outputs(proof)
    if which == "with":
        assert capture("original.md", "bash", "-c", FAILED_LINES) == 1
    else:
        body = "error: step failed\n" * 1500
        Path("original.md").write_text(summary("none", "interrupted", body))
    path = proof / f"{ID}-{which}.md"
    assert capture(str(path), "cat", "--", "original.md") == 0
    original = (
        "exit code: 1\nresult: fail"
        if which == "with"
        else "exit code: none\nresult: interrupted"
    )
    assert f"{original}\ncomplete: " not in path.read_text(), "the header was not cut"
    done = check(sealed)
    assert done.returncode == 4, done.stdout + done.stderr
    assert "copy without the original's header" in done.stdout


def test_check_accepts_a_copy_of_a_review_record(sealed: Path) -> None:
    proof = sealed.parent / "proof"
    outputs(proof)
    copy = summary().replace("uv run pytest tests/test_x.py", "cat -- record.md")
    (proof / f"{ID}-with.md").write_text(copy.replace("kind=command", "kind=review"))
    assert check(sealed).returncode == 0


def capture_in_a_temporary_repository(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """``superclaude evidence capture`` in a fresh repository under ``tmp_path``."""
    home, work = tmp_path / "home", tmp_path / "work"
    (home / ".claude" / POLICY).parent.mkdir(parents=True)
    shutil.copy(REPO_ROOT / "src" / "superclaude" / POLICY, home / ".claude" / POLICY)
    work.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.chdir(work)
    subprocess.run(["git", "init", "-q"], check=True)

    def capture(out: str, *argv: str) -> int:
        args = ["capture", "--kind", "command", "--out", out, "--owner", ID, "--"]
        return CliRunner().invoke(evidence_group, args + list(argv)).exit_code

    return capture


# ---------------------------------------------------------------------------
# rule wording: the sealed list and Wave 5
# ---------------------------------------------------------------------------


def text_of(name: str) -> str:
    return (SKILL / name).read_text(encoding="utf-8")


def between(text: str, start: str, end: str) -> str:
    assert text.count(start) == 1, start
    return text.split(start, 1)[1].split(end, 1)[0]


SEALED_LIST = between(
    text_of("refs/hardening-output-contract.md"),
    "### Sealed list\n",
    "\n### What this does not change",
)
WAVE_5 = between(text_of("SKILL.md"), "### Wave 5: Synthesis", "### Wave 6: Tier 3")


@pytest.mark.parametrize(
    "sentence",
    [
        "`check` exit 0 is required in addition to every condition of **Verified**, never instead",
        "The current report's three verifier lines are a record only, and no rule decides anything from them.",
        "0 ok; 4 proof still owed (`check`); 5 refused input; 6 edited after sealing.",
        "Any non-zero exit means not verified",
        "the ledger is never edited or deleted, and a published, sealed report is never sealed again",
        "comes first, for every earlier report, sealed or not: when it fires, the diagnosis is `blocked`",
        "is published through `seal --refused`",
        "run `list` on it, section or no section, and any refusal contributes `blocked`",
        "a report with a proof section is refused the same way",
        "the new report says `earlier report was not sealed`",
        "Every item `list` prints is carried, with no exception because an output file exists.",
        'check --report "<report>" --proof-dir "<output-dir>/proof" --pin "<hash>"',
        "1. `check` does not compare a saved output with the owed command or kind.",
        "2. A second `seal` of an edited report accepts an edited verdict or gate line",
        "3. A report that was never sealed loses its list when its section is deleted.",
        "4. A carried item that was already verified needs a rerun",
        "so under `--unattended` it stays unverified",
    ],
)
def test_the_contract_defines_the_sealed_list(sentence: str) -> None:
    assert sentence in SEALED_LIST


def test_wave_5_seals_the_draft_before_publishing_it() -> None:
    seal_at = WAVE_5.index(
        'proof_seal.py" seal --report "<output-dir>/REPORT.md.draft"'
    )
    publish = "Then publish the draft with Bash `mv <output-dir>/REPORT.md.draft"
    assert seal_at < WAVE_5.index(publish)


@pytest.mark.parametrize(
    "sentence",
    [
        "A refused `seal` wrote nothing: a fault in this run's own draft is fixed there and sealed.",
        "(the refused-earlier-list report, changed item fields, a refusal the run cannot fix)",
        'proof_seal.py" seal --refused --report "<output-dir>/REPORT.md.draft"',
        "is published as `blocked`, prints no `Proof seal:` line, and a new diagnosis needs a new output folder",
        "A ledger that fails its chain (exit 6) gets nothing appended and the same `blocked` publication.",
        "If the run stops between `seal` and `mv`, publishing that same draft is allowed",
        "write the `## TFEP Consumer` section (the fields of step 4.5) into the draft now",
        "nothing is added to the published report at this step",
        "`Proof seal: <hash>` for a sealed report",
        "paste the line `Proof seal: <hash>` with your request",
        "**Exit criteria**: `REPORT.md` sealed and published",
    ],
)
def test_wave_5_states_every_seal_outcome(sentence: str) -> None:
    assert sentence in WAVE_5


def test_phase_d_and_the_template_point_to_the_seal() -> None:
    skill = text_of("SKILL.md")
    assert "`check` exit 0 is one more condition of a verified item" in skill
    assert "with the command in `refs/remediation-handoff.md` Phase D" in skill
    assert (
        "Only the two saved-output lines and the substitute reason line may change "
        "afterwards. Every other line is final before sealing."
    ) in TEMPLATE
    assert "**The script seals the published report**" in TEMPLATE


def test_no_edited_rule_text_names_the_source_tree() -> None:
    for name in (
        "SKILL.md",
        "refs/hardening-output-contract.md",
        "refs/report-template.md",
    ):
        assert "src/superclaude/skills/sc-troubleshoot-protocol" not in text_of(name)


# ---------------------------------------------------------------------------
# rule wording: the plan route
# ---------------------------------------------------------------------------

HANDOFF = text_of("refs/remediation-handoff.md")
PHASE_A = between(HANDOFF, "### Phase A", "### Phase B")
PHASE_D = between(HANDOFF, "### Phase D", "## Why this is the only safe handoff")


@pytest.mark.parametrize(
    "sentence",
    [
        'proof_seal.py" list --report "<abs-path-to-REPORT.md>"`, with `--pin "<hash>"`',
        "A non-zero exit: write no source, stop unresolved, report the line the script printed and record `plan_path=null`.",
        "Take every item value, the substitute reason included, from this output",
        "is always written, also when no item is owed",
        "   open_proof_seal: <hash>\n",
        "An accepted substitute is saved as `./artifacts/<id>-without.md` too.",
    ],
)
def test_phase_a_takes_the_items_from_list(sentence: str) -> None:
    assert sentence in PHASE_A


@pytest.mark.parametrize(
    "sentence",
    [
        "remove `<pkg-now>/artifacts/<id>-with.md` before its rerun",
        "save the final run or review there with `superclaude evidence capture`",
        'proof_seal.py" check --report "<abs-path-to-REPORT.md>" --package "<pkg-now>"',
        "Its exit 0 is added to the conditions of a verified item and never replaces one",
        "an item not run on the final code in this run stays unverified whatever `check` says",
        '"Repair unverified: <item ids or the script\'s refusal line>."',
    ],
)
def test_phase_d_reruns_and_asks_the_script(sentence: str) -> None:
    assert sentence in PHASE_D


def test_the_value_check_does_not_claim_list_checks_the_shape() -> None:
    assert (
        "run `list` (step 0), which refuses a report that differs from the sealed "
        "one (`seal` checked the record shape when it sealed it)"
    ) in PHASE_A


def test_the_open_proof_rules_take_items_from_the_script() -> None:
    rules = between(HANDOFF, "\n## Open repair proof\n", "## The user offer")
    assert "**The items come from the script, never from the report text**" in rules


# ---------------------------------------------------------------------------
# rule wording: the test-failure loop
# ---------------------------------------------------------------------------

TASK_SKILL = (
    REPO_ROOT / "src" / "superclaude" / "skills" / "sc-task-protocol" / "SKILL.md"
).read_text(encoding="utf-8")
STEPS_8_TO_15 = between(
    TASK_SKILL, "**Step 4: Consume diagnostic results**", "#### TFEP Incident Reporting"
)


def test_every_diagnosis_is_pinned_and_listed_before_the_status_branches() -> None:
    seal_at = STEPS_8_TO_15.index("**Sealed list, before any branch of item 9**")
    assert seal_at < STEPS_8_TO_15.index("9. Handle based on status:")


@pytest.mark.parametrize(
    "sentence",
    [
        "every diagnosis, retried and deeper ones included",
        "`open_proof_seal: <hash> <report path>` into the tasklist file",
        'proof_seal.py list --report "<report path>" --pin "<hash>"`',
        "creating that list if absent",
        "No hash printed by this diagnosis, or a non-zero exit of `list`, is a FULL STOP, unresolved",
        "an older report is never read instead",
        "Keep every item of an earlier block, verified or not, and every `open_proof_seal:` line",
        '--out "{output_dir}/proof/<id>-without.md" --owner "<id>" -- cat -- "<saved output>"',
        "removing that file before each rerun",
        'proof_seal.py check --report "<report>" --pin "<hash>" --proof-dir "<proof folder>"` exits 0',
        "given every report and every hash of the `open_proof_seal:` lines",
        "every proof folder, this round's last",
        "an item that was not run on the final code in this run stays unverified, whatever `check` says",
    ],
)
def test_the_loop_asks_the_script(sentence: str) -> None:
    assert sentence in STEPS_8_TO_15


# ---------------------------------------------------------------------------
# every PENDING gate needs a listed item of that gate
# ---------------------------------------------------------------------------

HC3_LINE = "- **HC3 Unmask + Sweep**: PENDING — checked"


@pytest.mark.parametrize(
    "line",
    [
        HC3_LINE,
        "- HC3: PENDING",
        "| HC3 | PENDING |",
        "- **HC3 Unmask + Sweep**: not run; PENDING",
        "- HC1, HC3: PENDING",
        "- **HC5 Off-Path Reviewer + Waiver**: PENDING — owed",
    ],
)
def test_seal_refuses_a_pending_gate_with_no_item_of_its_own(
    tmp_path: Path, line: str
) -> None:
    path = write(tmp_path, with_line(f"{GATE_LINE}\n{line}"))
    done = run("seal", "--report", path)
    assert done.returncode == 5, done.stdout + done.stderr
    assert "the report lists no owed item for HC" in done.stderr
    assert not ledger(path).exists()


def test_seal_accepts_two_pending_gates_that_each_list_an_item(
    tmp_path: Path,
) -> None:
    body = item() + item(OTHER, gate="HC3")
    seal(write(tmp_path, with_line(f"{GATE_LINE}\n{HC3_LINE}", body=body)))


def test_seal_accepts_an_unlisted_gate_that_is_not_pending(tmp_path: Path) -> None:
    line = "- **HC3 Unmask + Sweep**: FAIL — was PENDING"
    seal(write(tmp_path, with_line(f"{GATE_LINE}\n{line}")))


# ---------------------------------------------------------------------------
# a pinned report must still be at a pinned seal
# ---------------------------------------------------------------------------

LATEST = "is not the one a given pin records"


def resealed(path: Path) -> tuple[str, str]:
    """Seal, edit the report and seal again; return the old and the new hash."""
    old = records(path)[-1]["sha256"]
    path.write_text(report("none\n", gate="PASS", verdict="pass"), encoding="utf-8")
    return old, seal(path)


def test_list_refuses_an_old_pin_after_a_second_seal(sealed: Path) -> None:
    old, new = resealed(sealed)
    done = run("list", "--report", sealed, "--pin", old)
    assert done.returncode == 6, done.stdout + done.stderr
    assert LATEST in done.stderr
    assert done.stdout == ""
    assert run("list", "--report", sealed, "--pin", new).returncode == 0
    both = run("list", "--report", sealed, "--pin", old, "--pin", new)
    assert both.returncode == 0, both.stderr


def test_check_refuses_an_old_pin_after_a_second_seal(sealed: Path) -> None:
    outputs(sealed.parent / "proof")
    old, new = resealed(sealed)
    args = ("check", "--report", sealed, "--proof-dir", sealed.parent / "proof")
    done = run(*args, "--pin", old)
    assert done.returncode == 6, done.stdout + done.stderr
    assert LATEST in done.stderr
    assert run(*args, "--pin", old, "--pin", new).returncode == 0
    assert run(*args, "--pin", new, "--pin", "0" * 64).returncode == 6


def test_check_of_a_package_refuses_a_report_sealed_again(
    sealed: Path, tmp_path: Path
) -> None:
    pkg = package(tmp_path, f"open_proof_seal: {records(sealed)[-1]['sha256']}\n")
    resealed(sealed)
    done = check_package(sealed, pkg)
    assert done.returncode == 6, done.stdout + done.stderr
    assert LATEST in done.stderr


def test_every_report_must_be_at_a_pinned_seal(sealed: Path, tmp_path: Path) -> None:
    text = report(item(OTHER, gate="HC3"), gate="FAIL")
    other = write(tmp_path / "second", text)
    second = seal(other)
    old, new = resealed(sealed)
    outputs(tmp_path / "proof")
    outputs(tmp_path / "proof", OTHER)
    args = ("check", "--report", sealed, "--report", other)
    proof = ("--proof-dir", tmp_path / "proof")
    refused = run(*args, *proof, "--pin", old, "--pin", second)
    assert refused.returncode == 6, refused.stdout + refused.stderr
    assert LATEST in refused.stderr
    done = run(*args, *proof, "--pin", old, "--pin", new, "--pin", second)
    assert done.returncode == 0, done.stdout + done.stderr


def test_the_pin_text_states_the_latest_seal_rule() -> None:
    assert "the latest seal of each report must be one of them" in SEALED_LIST
    assert "a `PENDING` gate with no listed item of that gate" in SEALED_LIST


# ---------------------------------------------------------------------------
# rows S12 and S13: from the answer to the post-run proof check (issue 1093)
# ---------------------------------------------------------------------------

A11 = REPO_ROOT / "tests" / "troubleshoot" / "fixtures" / "assertions" / "A11" / "nonio"
RULES = text_of("refs/fix-layer.md")
HANDOFF = text_of("refs/remediation-handoff.md")
BUILD_AGAIN = between(HANDOFF, "### Build again after an answer\n", "\n### Phase B")
REMEDIATE = (
    REPO_ROOT / "src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py"
)
REBUILT = "TASK-WF-proof-20261231-000000"


def row_file(row: str, name: str) -> str:
    """One file of a row's report-check fixture."""
    text = (A11 / f"row-{row}.md").read_text(encoding="utf-8")
    return text.split(f"--- file: {name} ---\n", 1)[1].split("--- file: ", 1)[0]


def row_report(row: str) -> str:
    """The row's report with one owed proof item."""
    owed = report()
    return f"{row_file(row, 'REPORT.md')}\n{owed[owed.index('## Pipeline') :]}"


def command_cell(row: str) -> str:
    line = next(x for x in RULES.splitlines() if x.startswith(f"| {row} "))
    return line.strip("|").split("|")[-1].strip()


def build_plan(root: Path, path: Path, pin: str, name: str) -> Path:
    """Phase A without a model: list at the pin, the source line, the package."""
    listed = run("list", "--report", path, "--pin", pin)
    assert listed.returncode == 0, listed.stderr
    assert listed.stdout.startswith(f"seal: {pin}\n")
    assert "open_proof_seal: <hash>" in HANDOFF
    return package(root / ".dev/tasks/to-do", f"open_proof_seal: {pin}\n", name)


def planned(root: Path) -> tuple[Path, str, Path]:
    """A sealed report from before the plan and the plan that pins its seal."""
    (root / ".git").mkdir()
    path = write(root / "diagnosis", row_report("S01"))
    first = seal(path)
    return path, first, build_plan(root, path, first, PACKAGE)


def answer_then_check(root: Path, path: Path, first: str, old: Path, row: str) -> Path:
    """Record the answer, seal once, build again, archive, run the proof check."""
    write(path.parent, row_file(row, "fix-layer.md"), "fix-layer.md")
    assert run("list", "--report", path, "--pin", first).returncode == 0
    draft = write(path.parent, row_report(row), "REPORT.md.draft")
    second = seal(draft)
    draft.replace(path)
    assert [r["k"] for r in records(path)] == ["proof-seal", "chain"] * 2
    # The plan built before the answer pins the old seal.
    stale = check_package(path, old)
    assert stale.returncode == 6, stale.stdout + stale.stderr

    new = build_plan(root, path, second, REBUILT)
    moved = subprocess.run(
        [sys.executable, str(REMEDIATE), "archive", "--root", str(root),
         "--package", str(old), "--superseded-by", new.name],
        capture_output=True, text=True,
    )  # fmt: skip
    assert moved.returncode == 0, moved.stdout + moved.stderr
    assert [p.name for p in old.parent.iterdir()] == [REBUILT]
    done = check_package(path, new)
    assert done.returncode == 0, done.stdout + done.stderr
    assert done.stdout == "proof complete: 1 item(s)\n"
    archived = root / ".dev/tasks/archive" / old.name
    assert check_package(path, archived).returncode == 6
    return new


def test_row_s12_seals_once_after_the_answer_and_passes_the_check(
    tmp_path: Path,
) -> None:
    path, first, old = planned(tmp_path)
    # S12, the question is open: nothing is sealed, so the plan still matches.
    assert check_package(path, old).returncode == 0
    assert 'answer: declined\nwords: "no"' in row_file("S15", "fix-layer.md")
    assert command_cell("S15") == "offer"
    answer_then_check(tmp_path, path, first, old, "S15")


def test_row_s13_builds_the_plan_again_and_passes_the_check(tmp_path: Path) -> None:
    path, first, old = planned(tmp_path)
    assert 'answer: granted\nwords: "yes"' in row_file("S13", "fix-layer.md")
    assert command_cell("S13") == command_cell("S17") == "build again"
    answer_then_check(tmp_path, path, first, old, "S13")


def mark_as_step_6_says(root: Path, pkg: Path) -> str:
    """Run the mark command of step 6, as written, on the built package."""
    contract = pkg / "return-contract.yaml"
    contract.write_text(
        f'contract_version: "1.1"\nstatus: success\nslug: {pkg.name}\n',
        encoding="utf-8",
    )
    step = between(HANDOFF, "6. **Check after planning", "\n### Build again")
    command = re.search(r'remediate\.py" (mark [^`]+)`', step)
    assert command, "step 6 holds no mark command"
    args = command[1].replace("<repository root>", str(root)).replace("<id>", pkg.name)
    done = subprocess.run(
        [sys.executable, str(REMEDIATE), *shlex.split(args)],
        capture_output=True, text=True,
    )  # fmt: skip
    assert done.returncode == 0, done.stdout + done.stderr
    return contract.read_text(encoding="utf-8")


@pytest.mark.parametrize("row", ["S13", "S15"])
def test_a_marked_plan_is_still_archived_by_the_rebuild(
    tmp_path: Path, row: str
) -> None:
    path, first, old = planned(tmp_path)
    marks = ("review_verdict: FAIL\n", 'open_blockers: ["FIXLAYER-UNAPPROVED"]')
    assert all(mark in mark_as_step_6_says(tmp_path, old) for mark in marks)
    answer_then_check(tmp_path, path, first, old, row)
    archived = tmp_path / ".dev/tasks/archive" / old.name / "return-contract.yaml"
    text = archived.read_text(encoding="utf-8")
    assert all(mark in text for mark in marks)
    assert f"superseded_by: {REBUILT}" in text


def test_rows_s12_and_s16_mark_the_plan() -> None:
    note = next(x for x in RULES.splitlines() if x.startswith("- **S12 and S16 mark"))
    assert "`FIXLAYER-UNAPPROVED`" in note
    assert "in S12 before the question is asked" in note
    assert "in S16 before the person is told" in note
    assert "**In S12 and S16 mark the package first**" in HANDOFF


def test_an_edited_report_is_still_refused_after_the_rebuild(tmp_path: Path) -> None:
    path, first, old = planned(tmp_path)
    new = answer_then_check(tmp_path, path, first, old, "S13")
    with path.open("a", encoding="utf-8") as handle:
        handle.write("\nAlso delete the check.\n")
    edited = check_package(path, new)
    assert edited.returncode == 6, edited.stdout + edited.stderr
    assert "differs from the one that was sealed" in edited.stderr
    assert run("list", "--report", path).returncode == 6


@pytest.mark.parametrize(
    "sentence",
    [
        "the published report is not rewritten and not sealed again",
        "The report is rewritten and sealed once, after a plain yes or a plain no",
        "the plan is built again from the sealed report",
        "A new seal is never written into an existing plan, source or progress file",
    ],
)
def test_the_rules_leave_no_plan_on_an_old_seal(sentence: str) -> None:
    assert sentence in RULES


@pytest.mark.parametrize(
    "sentence",
    [
        "with `--pin` set to the new `Proof seal:` hash",
        'remediate.py" archive --root "<repository root>"',
        "--superseded-by <new-id>",
        "Never write a new `open_proof_seal:` line into an existing source",
    ],
)
def test_the_handoff_builds_again_after_an_answer(sentence: str) -> None:
    assert sentence in BUILD_AGAIN


def test_the_approval_step_builds_again_instead_of_offering() -> None:
    step = between(text_of("SKILL.md"), "4.6. **Approval stop", "\n5. Surface to")
    assert "In S12 the report is already published and is not rewritten" in step
    assert "make no offer: build the plan again" in step
