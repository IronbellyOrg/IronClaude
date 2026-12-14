"""Pins for the unattended mode of /sc:spec-panel-stoprule (issue 734).

Enforcement type: STATIC for the section and skill pins (they prove the text exists), EXECUTABLE
for the status fixtures and the independence fixture (they run stoprule.py and read what it wrote).
stoprule.py, the rubric, the canaries and the grader agent are out of scope and stay unchanged; this
file only reads them. The helpers of tests/skills/test_stoprule_script.py build the real reports.
"""

import hashlib
import inspect
import json
import re
import shutil
from pathlib import Path

import pytest

from tests.skills import test_stoprule_script

T = test_stoprule_script  # its helpers build the real reports
sr = T.sr

_REPO = Path(__file__).resolve().parents[2]
COMMAND = _REPO / "src/superclaude/commands/spec-panel-stoprule.md"
SKILL = _REPO / "src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md"
PLUGIN_COMMAND = _REPO / "plugins/superclaude/commands/spec-panel-stoprule.md"
PLUGIN_SKILL = (
    _REPO / "plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md"
)

# The same pattern as _ORCA_NAME_RE in tests/skills/test_worker_contract.py.
ORCA_NAME_RE = re.compile(
    r"\borca(-ide)?\s+(orchestration|worktree|terminal|agent)\b", re.I
)
SKILL_HEADING = "## Unattended mode (worker run)"


def text(path):
    return path.read_text(encoding="utf-8")


def command_section(body):
    """The text of `## Unattended mode` up to the next `## ` heading."""
    lines = body.splitlines()
    start = next(i for i, ln in enumerate(lines) if ln.rstrip() == "## Unattended mode")
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
        len(lines),
    )
    return "\n".join(lines[start:end])


def skill_section(body):
    assert body.count(SKILL_HEADING) == 1, "the worker-run section is not there once"
    return body.split(SKILL_HEADING, 1)[1].split("\n## ", 1)[0]


# --- section pins (command) ---------------------------------------------------------------

COMMAND_PHRASES = (
    "WORKER-CONTRACT.md",
    "--report-dir",
    "return-contract.yaml",
    "--mode critique",
    "paths git ignores are left out (WC-4)",
    # each refused flag is named as refused
    "`--mode socratic`, `--mode discussion` or a missing `--mode` is refused",
    "`--improve` is refused",
    "the attended `--output <file>` is refused under `--unattended`",
    "one without the other is refused before any work with a `failed` contract naming the missing flag",
    # independence, and the input plan is never written
    "never the Task that wrote the plan and never the Task that builds it",
    "the input plan bytes are never changed",
)
COMMAND_FORBIDDEN = ("src/superclaude/", "AskUserQuestion", "nested/")


def check_command_section(body):
    section = command_section(body)
    for phrase in COMMAND_PHRASES:
        assert phrase in section, f"command section lacks {phrase!r}"
    for bad in COMMAND_FORBIDDEN:
        assert bad not in section, f"command section names {bad!r}"
    assert not ORCA_NAME_RE.search(section), "command section names an Orca command"
    assert len(body.splitlines()) <= 500, "the command file is over 500 lines"


def test_command_section_pins():
    check_command_section(text(COMMAND))


@pytest.mark.parametrize("phrase", COMMAND_PHRASES)
def test_command_section_check_fails_when_a_phrase_is_removed(phrase):
    body = text(
        COMMAND
    )  # every occurrence goes: a phrase may also appear outside the section
    with pytest.raises(AssertionError):
        check_command_section(body.replace(phrase, ""))


@pytest.mark.parametrize("bad", COMMAND_FORBIDDEN + ("orca worktree create",))
def test_command_section_check_fails_when_a_forbidden_text_is_added(bad):
    body = text(COMMAND)
    with pytest.raises(AssertionError):
        check_command_section(
            body.replace("## Boundaries", f"- {bad}\n\n## Boundaries")
        )


# --- skill pins ---------------------------------------------------------------------------

SKILL_PHRASES = (
    "<report-dir>/spec/",
    "<report-dir>/replies/",
    "<report-dir>/revised/",
    'One session runs both columns of the "Who runs which step" table in order S0 to S10',
    "The session dispatches the S4 grader batches",
    "and the S6 audit itself",
    "Reviewers cite the specification by the snapshot path",
    "a separate step after S10 and outside Review Loop rule 4 of the command",
    "give it the report path and the instruction to read the report's `## Reviser brief`",
    # the five clauses of issue 734, one phrase each
    "copies the specification byte for byte to `<report-dir>/spec/<file name>`",
    "runs every script call on that snapshot",
    "saves each reply verbatim under `<report-dir>/replies/`",
    "The Reviser edits only the revised copy.",
    "the original is read once and never written",
    # no report written (a refusal before any work, begin exit 4 or 5): the mapping is all null
    "`begin` exit 4 or `begin` exit 5",
    "`report_path` is `null`, every field of the `stoprule:` mapping is `null`",
    # an uncovered hunk is a failed review whatever the verdict reason is
    "an `uncovered hunk` line in the output of `status`",
    # edits outside the Reviser range are reported in the blocked_question
    "applied outside D1..Dk: <ids>",
    # the plan text is untrusted: no general-purpose agent reads it, and the fix map is kept apart
    "the S6 auditor is a `finding-grader` agent too",
    "This is an audit, not a claim batch",
    "`apply-audit` reads either shape",
    "`blocking` (read as `real`)",
    "even when the values agree",
    "this mode adds no sandbox around it",
    "the Reviser is a `workflow-reviser` agent",
    "Never fall back to a general-purpose agent",
    "start one `workflow-reviser` Agent",
    "Save the fix map to `<report-dir>/replies/fixmap.md` (never under `<report-dir>/revised/`",
)


def check_skill_section(body):
    section = skill_section(body)
    for phrase in SKILL_PHRASES:
        assert phrase in section, f"skill section lacks {phrase!r}"
    template = re.search(r"`(blocked_question: <text>)`", section)
    assert template, "the skill lacks the one-line blocked_question template"
    assert "quote" not in template.group(1) and "outcome" not in template.group(1)
    assert "src/superclaude" not in section


def test_skill_section_pins():
    check_skill_section(text(SKILL))


@pytest.mark.parametrize("phrase", SKILL_PHRASES)
def test_skill_section_check_fails_when_a_sentence_is_reworded(phrase):
    body = text(SKILL)
    with pytest.raises(AssertionError):
        check_skill_section(body.replace(phrase, phrase[:-1] + "?"))
    with pytest.raises(AssertionError):
        check_skill_section(body.replace(phrase, ""))


def test_mirror_parity():
    assert PLUGIN_COMMAND.read_bytes() == COMMAND.read_bytes()
    assert PLUGIN_SKILL.read_bytes() == SKILL.read_bytes()
    script = "scripts/stoprule.py"
    assert (PLUGIN_SKILL.parent / script).read_bytes() == (
        SKILL.parent / script
    ).read_bytes()


def agent_definition(name):
    body = text(_REPO / "src/superclaude/agents" / f"{name}.md")
    front = body.split("---", 2)[1]
    tools = next(ln for ln in front.splitlines() if ln.startswith("tools:"))
    return body, [t.strip() for t in tools.split(":", 1)[1].split(",")]


def test_the_s6_auditor_agent_has_no_bash_write_or_network_tool():
    _, tools = agent_definition("finding-grader")
    assert tools == ["Read"], tools
    plugin_agent = _REPO / "plugins/superclaude/agents/finding-grader.md"
    assert (
        plugin_agent.read_bytes()
        == (_REPO / "src/superclaude/agents/finding-grader.md").read_bytes()
    )


def test_the_s6_auditor_reply_shape_is_the_one_the_parser_reads():
    """The auditor is the finding-grader agent, whose reply line has cid, blocking, q2 and why:
    parse_audit_reply must read exactly that shape (see test_stoprule_script.py for the cases)."""
    body, _ = agent_definition("finding-grader")
    example = re.search(r'\{"cid":[^\n]*\}', body)
    assert example, "the agent definition lost its reply example"
    line = json.loads(example.group(0))
    assert set(line) == {"cid", "blocking", "q2", "why"}
    line["cid"] = "A1"
    got, error = sr.parse_audit_reply(json.dumps(line), ["A1"])
    assert error is None and got["A1"]["real"] is line["blocking"]


# --- the status table and the exit codes and reasons of stoprule.py -------------------------

ROW_KEYS = {  # outcome -> text that identifies its row of the skill's table
    "begin4": "`begin` exit 4",
    "failed": "`check` exit 6",
    "pass": "verdict PASS",
    "fail123": "at review 1, 2 or 3",
    "fail4": "at review 4",
}


def table_rows(body):
    """The (condition, status cell) pairs of the worker-status table, in order."""
    rows = []
    for line in skill_section(body).splitlines():
        if line.startswith("|") and not re.match(r"^\|[-| ]+\|$", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            assert len(cells) == 2, f"table row has {len(cells)} cells: {line}"
            rows.append(tuple(cells))
    assert rows[0] == ("Condition", "Worker status"), rows[0]
    return rows[1:]


def table_status(rows, key):
    hits = [status for cond, status in rows if ROW_KEYS[key] in cond]
    assert len(hits) == 1, f"{key}: {len(hits)} rows hold {ROW_KEYS[key]!r}"
    return re.search(r"`(\w+)`", hits[0]).group(1)


def verdict_reasons():
    """The (value, reason) pairs compute_verdict assigns, read from its source."""
    src = inspect.getsource(sr.compute_verdict)
    return set(
        re.findall(r'value, reason = \(?\s*"(PASS|FAIL)",\s*"([a-z-]+)"', src, re.S)
    )


def classify(begin_exit, check_exit, report_text):
    """(table row, worker status) for one finished review, from the exit codes of the script
    and the last sentinel and last line of its report."""
    if begin_exit == sr.EXIT_HALT:
        return "begin4", "blocked"
    if begin_exit == sr.EXIT_STOP:  # no report was written: nothing to read
        return "failed", "failed"
    sentinel = sr.parse_sentinel(report_text) or {}
    last = sr.last_line(report_text)
    if (
        begin_exit == sr.EXIT_STOP
        or check_exit == sr.EXIT_TAMPER
        or not sentinel
        or sentinel["reason"] == "incomplete"
        or int(sentinel["unconfirmed"]) > 0
        or "\n- uncovered hunk "
        in report_text  # the report's ## Computed result lists it
    ):
        return "failed", "failed"
    if last == "verdict: PASS" and check_exit == sr.EXIT_OK:
        return "pass", "succeeded"
    review = int(sentinel["review"].split("/")[0])
    assert last == "verdict: FAIL" and sentinel["reason"] in (
        "confirmed",
        "unresolved-prior",
    ), (last, sentinel)
    return ("fail123" if review in (1, 2, 3) else "fail4"), "blocked"


def check_status_table(skill_body, outcomes):
    """Every fixture: the status this file computes equals the status of the skill's row."""
    rows = table_rows(skill_body)
    for name, outcome in outcomes.items():
        key, status = classify(
            outcome["begin"], outcome["check"], outcome["report_text"]
        )
        assert status == outcome["status"], f"{name}: classify gave {status}"
        assert table_status(rows, key) == status, (
            f"{name}: the skill's {key} row does not say {status}"
        )


def check_table_codes(skill_body):
    """The table names the exit codes and reasons the script really uses, failed row first."""
    rows = table_rows(skill_body)
    conds = [c for c, _ in rows]
    by_key = {}
    for key in ROW_KEYS:
        found = [c for c in conds if ROW_KEYS[key] in c]
        assert len(found) == 1, f"{key}: {len(found)} rows hold {ROW_KEYS[key]!r}"
        by_key[key] = found[0]
    assert f"exit {sr.EXIT_HALT}" in by_key["begin4"]
    assert f"exit {sr.EXIT_STOP}" in by_key["failed"]
    assert f"exit {sr.EXIT_TAMPER}" in by_key["failed"]
    reasons = {r for _, r in verdict_reasons()}
    assert reasons == {"confirmed", "unresolved-prior", "incomplete", "none"}, reasons
    assert "`reason=incomplete`" in by_key["failed"]
    assert "`unconfirmed=`" in by_key["failed"]
    assert (
        "`confirmed`" in by_key["fail123"] and "`unresolved-prior`" in by_key["fail123"]
    )
    assert "`confirmed`" in by_key["fail4"] and "`unresolved-prior`" in by_key["fail4"]
    order = [conds.index(by_key[k]) for k in ("failed", "pass", "fail123", "fail4")]
    assert order == sorted(order), "the failed row is not first among the verdict rows"


def test_script_exit_codes_and_reasons_are_the_ones_the_table_names():
    assert (sr.EXIT_OK, sr.EXIT_HALT, sr.EXIT_STOP, sr.EXIT_TAMPER) == (0, 4, 5, 6)
    check_table_codes(text(SKILL))


def test_table_check_fails_when_a_code_or_reason_is_dropped():
    body = text(SKILL)
    for old in ("`check` exit 6", "`unconfirmed=`", "`begin` exit 4 (no report"):
        assert old in body, old
        with pytest.raises(AssertionError):
            check_table_codes(body.replace(old, "x", 1))


# --- status fixtures: real finalized reports ------------------------------------------------


def sub(tmp_path, name):
    d = tmp_path / name
    d.mkdir()
    return d


def spec_variant(base, changes):
    lines = base.splitlines()
    for number, new in changes.items():
        lines[number - 1] = new
    return "\n".join(lines) + "\n"


LINE3 = "Line 3: the Pedalbay kiosk now releases a locker only after the rider scans out (fixed text)."
LINE9 = "Line 9: refunds are paid to the original card within two days of the dispute (fixed text)."
LINE5 = "Line 5: the Pedalbay kiosk now charges the deposit when the rider scans in (fixed text)."
LINE7 = "Line 7: the Pedalbay kiosk now logs every scan out (fixed text)."
OPEN_PRIOR = {"k": "prior", "id": "R1-1", "status": "open", "resolved_by": None}
CLAIM_LINE3 = T.claim("R1-1", "Line 3: the Pedalbay kiosk rule number 3 applies")


def outcome(report, spec, status, begin=0, check=None):
    if check is None:
        check = T.run("check", "--report", report, "--spec", spec)[0]
    return {
        "begin": begin,
        "check": check,
        "report": report,
        "report_text": report.read_text(encoding="utf-8"),
        "status": status,
    }


@pytest.fixture(scope="module")
def outcomes(tmp_path_factory):
    root = tmp_path_factory.mktemp("stoprule-status")
    base = T.spec_lines()
    out = {}

    # PASS: nothing graded blocking, the audit finds nothing.
    d = sub(root, "pass")
    report, spec = T.full_review(d, 1, base, T.many_claims(2), lambda cid: False)
    out["pass"] = outcome(report, spec, "succeeded")

    # FAIL at review 1: one confirmed finding.
    d = sub(root, "chain")
    report1, spec1 = T.full_review(d, 1, base, [CLAIM_LINE3], lambda cid: True)
    out["fail-review-1"] = outcome(report1, spec1, "blocked")

    # FAIL at review 2 with an open prior finding.
    spec2_text = spec_variant(base, {3: LINE3, 9: LINE9})
    claims2 = [
        T.claim("R2-1", "now releases a locker only after the rider scans out"),
        {"k": "checked", "lines": "9"},
        OPEN_PRIOR,
    ]
    report2, spec2 = T.full_review(
        d, 2, spec2_text, claims2, lambda cid: False, prior=report1, baseline=spec1
    )
    out["fail-review-2-open-prior"] = outcome(report2, spec2, "blocked")

    # FAIL at review 2 with an open prior finding AND an uncovered changed hunk (line 9 is not
    # checked): the verdict reason stays unresolved-prior, the review is still incomplete.
    du = sub(root, "uncovered")
    ureport1, uspec1 = T.full_review(du, 1, base, [CLAIM_LINE3], lambda cid: True)
    uclaims = [
        T.claim("R2-1", "now releases a locker only after the rider scans out"),
        OPEN_PRIOR,
    ]
    ureport2, uspec2 = T.full_review(
        du, 2, spec2_text, uclaims, lambda cid: False, prior=ureport1, baseline=uspec1
    )
    out["fail-review-2-uncovered-hunk"] = outcome(ureport2, uspec2, "failed")

    # FAIL at review 3: not the cap, so a Reviser brief and no escalation section.
    spec3_text = spec_variant(spec2_text, {5: LINE5})
    claims3 = [{"k": "checked", "lines": "5"}, OPEN_PRIOR]
    report3, spec3 = T.full_review(
        d, 3, spec3_text, claims3, lambda cid: False, prior=report2, baseline=spec2
    )
    out["fail-review-3-open-prior"] = outcome(report3, spec3, "blocked")

    # FAIL at review 4, carrying the escalation section.
    spec4_text = spec_variant(spec3_text, {7: LINE7})
    claims4 = [{"k": "checked", "lines": "7"}, OPEN_PRIOR]
    report4, spec4 = T.full_review(
        d, 4, spec4_text, claims4, lambda cid: False, prior=report3, baseline=spec3
    )
    out["fail-review-4"] = outcome(report4, spec4, "blocked")

    # begin on that review-4 FAIL report exits 4 and writes no report.
    report5 = d / "report-r5.md"
    code, printed = T.run(
        "begin", "--report", report5, "--spec", spec4,
        "--re-review", report4, "--baseline", spec4,
    )  # fmt: skip
    assert code == sr.EXIT_HALT and not report5.exists(), printed
    out["begin-exit-4"] = {
        "begin": code,
        "check": None,
        "report": None,
        "report_text": None,
        "status": "blocked",
        "printed": printed,
    }

    # begin exit 5: the baseline does not match the prior report; no report is written, so the
    # worker status is failed and report_path and every stoprule: field are null.
    other = d / "other-baseline.md"
    other.write_text(T.spec_lines(tag="other"), encoding="utf-8")
    report5 = d / "report-r4-bad-baseline.md"
    code5, printed5 = T.run(
        "begin", "--report", report5, "--spec", spec2,
        "--re-review", report1, "--baseline", other,
    )  # fmt: skip
    assert code5 == sr.EXIT_STOP and not report5.exists(), printed5
    out["begin-exit-5"] = {
        "begin": code5,
        "check": None,
        "report": None,
        "report_text": None,
        "status": "failed",
        "printed": printed5,
    }

    # FAIL incomplete: the auditor reply is missing.
    d = sub(root, "incomplete")
    spec = d / "spec.md"
    spec.write_text(base, encoding="utf-8")
    report = d / "report.md"
    assert T.run("begin", "--report", report, "--spec", spec)[0] == 0
    T.sealed(report, spec, T.many_claims(2))
    T.grade_all(report, d, lambda cid: False)
    T.run("apply-audit", "--report", report)
    T.finalize(report)
    out["fail-incomplete"] = outcome(report, spec, "failed")

    # Mixed: one grader batch confirmed, the other rejected twice (reason confirmed, unconfirmed > 0).
    d = sub(root, "mixed")
    spec = d / "spec.md"
    spec.write_text(base, encoding="utf-8")
    report = d / "report.md"
    assert T.run("begin", "--report", report, "--spec", spec)[0] == 0
    records = T.sealed(report, spec, T.many_claims(8))
    batches = sr.build_batches(records, T.CANARIES)
    assert len(batches) == 2
    first = T.apply(report, d, batches[0], T.reply_by(batches[0], lambda cid: True))
    assert first[0] == 0, first
    assert T.apply(report, d, batches[1], "{}\n")[0] == 3
    assert T.apply(report, d, batches[1], "{}\n")[0] == 0
    T.finalize(report)
    out["mixed-confirmed-and-unconfirmed"] = outcome(report, spec, "failed")

    # A finalized report whose ledger was edited afterwards: check exits 6.
    d = sub(root, "tamper")
    report, spec = T.full_review(d, 1, base, [CLAIM_LINE3], lambda cid: True)
    report.write_text(
        text(report).replace("double charges the rider", "charges the rider once"),
        encoding="utf-8",
    )
    out["tampered"] = outcome(report, spec, "failed")
    return out


def test_every_finalized_fixture_report_passes_check(outcomes):
    for name, item in outcomes.items():
        if item["report"] is not None and name != "tampered":
            assert item["check"] == sr.EXIT_OK, name
    assert outcomes["tampered"]["check"] == sr.EXIT_TAMPER


def test_the_fixtures_have_the_shape_the_table_assumes(outcomes):
    def sentinel(name):
        return sr.parse_sentinel(outcomes[name]["report_text"])

    assert sr.last_line(outcomes["pass"]["report_text"]) == "verdict: PASS"
    assert sentinel("fail-review-1")["review"] == "1/4"
    assert sentinel("fail-review-2-open-prior")["review"] == "2/4"
    assert sentinel("fail-review-2-open-prior")["reason"] == "unresolved-prior"
    uncovered = sentinel("fail-review-2-uncovered-hunk")
    assert (
        uncovered["reason"] == "unresolved-prior" and int(uncovered["unconfirmed"]) == 0
    )
    assert (
        "\n- uncovered hunk " in outcomes["fail-review-2-uncovered-hunk"]["report_text"]
    )
    assert sentinel("fail-review-3-open-prior")["review"] == "3/4"
    assert "## Reviser brief" in outcomes["fail-review-3-open-prior"]["report_text"]
    assert (
        "## Escalation to the user"
        not in outcomes["fail-review-3-open-prior"]["report_text"]
    )
    assert sentinel("fail-review-4")["review"] == "4/4"
    assert "## Escalation to the user" in outcomes["fail-review-4"]["report_text"]
    assert "## Reviser brief" in outcomes["fail-review-1"]["report_text"]
    assert sentinel("fail-incomplete")["reason"] == "incomplete"
    mixed = sentinel("mixed-confirmed-and-unconfirmed")
    assert mixed["reason"] == "confirmed" and int(mixed["unconfirmed"]) > 0
    assert "ESCALATION" in outcomes["begin-exit-4"]["printed"]


def test_status_per_outcome_matches_the_skill_table(outcomes):
    check_status_table(text(SKILL), outcomes)


@pytest.mark.parametrize(
    ("row_marker", "wrong"),
    [
        ("`check` exit 6", "`blocked`"),  # incomplete (and exit 5, 6) mapped to blocked
        ("`begin` exit 4 (no report", "`failed`"),  # the exit 4 row mapped to failed
        ("verdict PASS", "`blocked`"),
        ("at review 1, 2 or 3", "`failed`"),
        ("at review 4", "`succeeded`"),
    ],
)
def test_status_check_fails_when_a_table_row_is_changed(outcomes, row_marker, wrong):
    body = text(SKILL)
    line = next(
        ln for ln in body.splitlines() if ln.startswith("|") and row_marker in ln
    )
    cond, status = line.strip().strip("|").split("|")
    changed = re.sub(r"`\w+`", wrong, status.strip(), count=1)
    broken_line = f"| {cond.strip()} | {changed} |"
    assert broken_line != line
    with pytest.raises(AssertionError):
        check_status_table(body.replace(line, broken_line), outcomes)


def test_the_original_table_passes_the_same_check(outcomes):
    check_status_table(text(SKILL), outcomes)
    check_table_codes(text(SKILL))


# --- independence fixture -------------------------------------------------------------------


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_the_original_plan_is_unchanged_and_every_write_is_in_the_report_directory(
    tmp_path,
):
    body = text(SKILL)
    # the paths come from the skill text
    dirs = set(re.findall(r"<report-dir>/(spec|replies|revised)/", skill_section(body)))
    assert dirs == {"spec", "replies", "revised"}
    plan_dir = sub(tmp_path, "plan")
    original = plan_dir / "plan.md"
    original.write_text(T.spec_lines(), encoding="utf-8")
    before = sha(original)

    rd = sub(tmp_path, "report-dir")
    for name in sorted(dirs):
        (rd / name).mkdir()
    snapshot = rd / "spec" / original.name
    shutil.copyfile(original, snapshot)
    assert sha(snapshot) == before  # byte for byte
    report = rd / "spec-panel-stoprule-report.md"
    assert T.run("begin", "--report", report, "--spec", snapshot)[0] == 0
    T.sealed(report, snapshot, [CLAIM_LINE3])
    T.grade_all(report, rd / "replies", lambda cid: True)
    T.finalize(report)
    assert T.run("check", "--report", report, "--spec", snapshot)[0] == sr.EXIT_OK

    # the Reviser's copy: the snapshot edited, never the original
    revised = rd / "revised" / original.name
    revised.write_text(spec_variant(text(snapshot), {3: LINE3}), encoding="utf-8")
    rd2 = sub(tmp_path, "report-dir-2")
    report2 = rd2 / "spec-panel-stoprule-report.md"
    code, printed = T.run(
        "begin", "--report", report2, "--spec", revised,
        "--re-review", report, "--baseline", snapshot,
    )  # fmt: skip
    assert code == 0, printed
    assert (
        next(r for r in sr.load_ledger(text(report2)) if r["k"] == "begin")["review"]
        == 2
    )

    assert sha(original) == before
    written = {p for p in tmp_path.rglob("*") if p.is_file()} - {original}
    assert written, "no file was written"
    assert all(rd in p.parents or rd2 in p.parents for p in written), sorted(written)
    assert any((rd / "replies").iterdir()), "no reply was saved under replies/"
