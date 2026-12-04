"""Static checks for the Orca run-use test procedure (issue 755, item 4).

The procedure is read through the module-level PROCEDURE_PATH and the result file
through RESULT_PATH, so a negative test can point them at a tmp_path copy.
The checks read text only: they never start Orca, never call `orca` and need no
network. CI-safe.
"""

import re
import sys
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]
PROCEDURE_PATH = _REPO / "docs" / "developer-guide" / "orca-run-use-test.md"
RESULT_PATH = _REPO / "docs" / "developer-guide" / "orca-run-use-test-result.md"
CONTRACT_PATH = _REPO / "src" / "superclaude" / "core" / "WORKER-CONTRACT.md"

LIVE_RUN_IDS = (
    "run_194a4f5c4a71",
    "run_c6c0e8864967",
    "run_3c5063203944",
    "run_71871571be85",
)
LIVE_RUNTIME_ID = "d5218d1b-e81d-43a0-ac24-d8d966aedc74"

HEADINGS = (
    "## Purpose",
    "## Hard rules",
    "## Isolation design",
    "## Guard",
    "## Steps",
    "## Observations",
    "## Cleanup",
)
REQUIRED_STRINGS = (
    "env -i",
    "ORCA_USER_DATA_PATH",
    "orca serve --no-pairing",
    "orca serve --no-pairing --bind 127.0.0.1",  # never an unpaired listener on every interface
    LIVE_RUNTIME_ID,
    "INCONCLUSIVE",
    "--ack",
    "consumer_fenced",
    '[ -n "$out" ]',  # a failed live read must not produce a count and a hash
    "jq -e -S .result",  # a reply with no .result must fail the live read too
    "LIVE READ FAILED",
)
GUARD_COMMANDS = ("orca status --json", "orca orchestration run-list --json")
OBSERVATIONS = ("O1", "O2", "O3", "O4", "O5")
# A mutating verb is a whole word; "serve" inside "Observations" does not count.
_MUTATING = re.compile(
    r"(?<![\w-])(run-create|run-use|worker-start|send|reply|serve|check|terminal create|repo add)(?![\w-])"
)
_STEP_MUTATING = re.compile(r"run-create|run-use")
_SETUP_MUTATING = re.compile(r"run-create|run-use|repo add|terminal create")


def _need(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def _section(text: str, heading: str) -> tuple:
    """Return (offset of the section body in text, body) for a `## ` heading."""
    match = re.search(rf"^{re.escape(heading)}$", text, re.MULTILINE)
    _need(match is not None, f"missing heading {heading}")
    start = match.end()
    nxt = re.search(r"^## ", text[start:], re.MULTILINE)
    end = start + nxt.start() if nxt else len(text)
    return start, text[start:end]


def _check_procedure(text: str) -> None:
    for heading in HEADINGS:
        _section(text, heading)
    for needle in REQUIRED_STRINGS:
        _need(needle in text, f"missing required string {needle!r}")
    _, observations = _section(text, "## Observations")
    for label in OBSERVATIONS:
        _need(
            re.search(rf"\b{label}\b", observations) is not None,
            f"## Observations does not name {label}",
        )

    lines = text.splitlines()
    for line in lines:
        if "orca " in line and _MUTATING.search(line):
            _need(
                "env -i" in line, f"mutating orca line without env -i: {line.strip()}"
            )
        if "orchestration reset" in line:
            _need(
                "never" in line.lower(),
                f"orchestration reset without 'never': {line.strip()}",
            )

    for run_id in LIVE_RUN_IDS:
        holding = [line for line in lines if run_id in line]
        _need(bool(holding), f"live Run id {run_id} is not listed")
        for line in holding:
            _need(
                "must not appear" in line,
                f"live Run id {run_id} on a line without 'must not appear'",
            )

    guard_start, guard = _section(text, "## Guard")
    guard_ends = []
    for command in GUARD_COMMANDS:
        at = guard.find(command)
        _need(at >= 0, f"## Guard does not contain {command!r}")
        guard_ends.append(guard_start + at)
    steps_start, steps = _section(text, "## Steps")
    first = _STEP_MUTATING.search(steps)
    _need(first is not None, "## Steps has no run-create or run-use line")
    _need(
        max(guard_ends) < steps_start + first.start(),
        "guard commands do not come before the first run-create or run-use step",
    )
    # Adding the repository and creating terminals also change the runtime, so
    # they may not come before Step 0 (the guard step) inside ## Steps.
    step0 = steps.find("**Step 0.")
    _need(step0 >= 0, "## Steps has no Step 0")
    early = _SETUP_MUTATING.search(steps)
    _need(
        early is not None and early.start() > step0,
        "a repo add, terminal create, run-create or run-use comes before Step 0",
    )


def test_procedure_has_isolation_guard_steps_and_observations():
    _check_procedure(PROCEDURE_PATH.read_text(encoding="utf-8"))


VERDICTS = ("PASS", "FAIL", "INCONCLUSIVE", "NOT RUN")
HEADER_KEYS = (
    "Verdict",
    "Date",
    "Orca version",
    "Disposable runtime id",
    "Live runtime id",
    "Procedure",
)
SECOND_RUN_SENTENCE = "A second Run is made only on the owner's decision given in chat"
SECOND_RUN_CLAUSE = "a disposable test showed `run-use` loses no queued messages"


def _header(text: str, key: str) -> list:
    return re.findall(rf"^{re.escape(key)}:[ \t]*(.*)$", text, re.MULTILINE)


def _check_result(text: str) -> None:
    verdicts = _header(text, "Verdict")
    _need(
        len(verdicts) == 1, f"expected exactly one Verdict: line, found {len(verdicts)}"
    )
    verdict = verdicts[0].strip()
    _need(verdict in VERDICTS, f"Verdict {verdict!r} is not one of {VERDICTS}")
    for key in HEADER_KEYS:
        _need(bool(_header(text, key)), f"missing header key {key}:")
    rows = {}
    for label in OBSERVATIONS:
        match = re.search(rf"^\|[ \t]*{label}[ \t]*\|.*$", text, re.MULTILINE)
        _need(match is not None, f"observation table has no row {label}")
        rows[label] = [
            cell.strip() for cell in match.group(0).strip().strip("|").split("|")
        ]
    for run_id in LIVE_RUN_IDS:
        _need(run_id not in text, f"live Run id {run_id} appears in the result file")
    if verdict in ("PASS", "FAIL"):
        disposable = _header(text, "Disposable runtime id")[0].strip()
        live = _header(text, "Live runtime id")[0].strip()
        _need(bool(disposable), f"{verdict} needs a Disposable runtime id")
        _need(bool(live), f"{verdict} needs a Live runtime id")
        _need(
            disposable != live,
            f"{verdict} needs a disposable runtime id different from the live one",
        )
        _need(
            disposable != LIVE_RUNTIME_ID,
            f"{verdict} disposable runtime id is the known live runtime id",
        )
        for label, cells in rows.items():
            _need(
                len(cells) >= 3 and bool(cells[2]),
                f"{verdict} needs an Output excerpt for {label}",
            )
        date = _header(text, "Date")[0].strip()
        _need(
            re.fullmatch(r"\d{4}-\d{2}-\d{2}", date) is not None,
            f"{verdict} needs a Date in YYYY-MM-DD form, found {date!r}",
        )


def _check_contract_link(text: str) -> None:
    for line in text.splitlines():
        if SECOND_RUN_SENTENCE in line:
            after = line.split(SECOND_RUN_SENTENCE, 1)[1]
            _need(
                SECOND_RUN_CLAUSE in after,
                "the second-Run sentence no longer names the disposable run-use test",
            )
            return
    raise AssertionError("the contract has no second-Run sentence")


def test_result_file_has_verdict_header_and_observation_rows():
    _check_result(RESULT_PATH.read_text(encoding="utf-8"))


def test_contract_still_points_at_the_disposable_test():
    _check_contract_link(CONTRACT_PATH.read_text(encoding="utf-8"))


# Negative cases: each mutated copy lives only under tmp_path, the module paths are
# pointed at it with monkeypatch, and the matching checker must raise AssertionError.
_THIS = sys.modules[__name__]


def _point(tmp_path, monkeypatch, attr: str, text: str) -> None:
    copy = tmp_path / f"{attr.lower()}.md"
    copy.write_text(text, encoding="utf-8")
    monkeypatch.setattr(_THIS, attr, copy)


def _swap_guard_and_steps(text: str) -> str:
    guard, steps = text.index("## Guard"), text.index("## Steps")
    after = text.index("## Observations")
    return text[:guard] + text[steps:after] + text[guard:steps] + text[after:]


def _filled_result(text: str) -> str:
    """The real result file turned into a complete PASS record."""
    rows = "\n".join(f"| O{i} | cmd | out | ok |" for i in range(1, 6))
    text = re.sub(r"(?s)\| O1 .*?\| O5 [^\n]*", rows, text)
    # Replace the whole header value, so the fixture does not depend on what the
    # real result file currently holds (empty headers, or a recorded result).
    for key, value in (
        ("Verdict", "PASS"),
        ("Date", "2026-12-03"),
        ("Orca version", "1.4.245"),
        ("Disposable runtime id", "disposable-1"),
        ("Live runtime id", "live-1"),
    ):
        text = re.sub(
            rf"^{key}:[ \t]*.*$", f"{key}: {value}", text, count=1, flags=re.MULTILINE
        )
    return text


PROCEDURE_MUTATIONS = {
    **{
        f"drop-heading-{h[3:].lower().replace(' ', '-')}": (
            lambda t, h=h: t.replace(f"{h}\n", "", 1),
            f"missing heading {h}",
        )
        for h in HEADINGS
    },
    "no-env-i-on-send": (
        lambda t: t.replace(
            "env -i $ENVV orca orchestration send", "$ENVV orca orchestration send", 1
        ),
        "mutating orca line without env -i",
    ),
    "no-env-i-on-check-ack": (
        lambda t: t.replace(
            'env -i $ENVV orca orchestration check --terminal "$COORD" --ack',
            '$ENVV orca orchestration check --terminal "$COORD" --ack',
            1,
        ),
        "mutating orca line without env -i",
    ),
    "no-env-i-on-terminal-create": (
        lambda t: t.replace(
            "env -i $ENVV orca terminal create", "$ENVV orca terminal create", 1
        ),
        "mutating orca line without env -i",
    ),
    "no-env-i-on-repo-add": (
        lambda t: t.replace("env -i $ENVV orca repo add", "$ENVV orca repo add", 1),
        "mutating orca line without env -i",
    ),
    "reset-without-never": (
        lambda t: t + "\norca orchestration reset --all\n",
        "orchestration reset without 'never'",
    ),
    **{
        f"drop-live-run-id-{i}": (
            lambda t, run_id=run_id: t.replace(run_id, "run_removed"),
            f"live Run id {run_id} is not listed",
        )
        for i, run_id in enumerate(LIVE_RUN_IDS, 1)
    },
    **{
        f"drop-guard-command-{i}": (
            lambda t, c=c: t.replace(c, c.replace("--json", "")),
            f"## Guard does not contain {c!r}",
        )
        for i, c in enumerate(GUARD_COMMANDS, 1)
    },
    "live-run-id-without-must-not-appear": (
        lambda t: t + "\nrun_194a4f5c4a71 is mentioned here\n",
        "on a line without 'must not appear'",
    ),
    "live-read-ignores-failure": (
        lambda t: t.replace(' && [ -n "$out" ]', "", 1),
        "missing required string '[ -n \"$out\" ]'",
    ),
    "serve-without-bind": (
        lambda t: t.replace(" --bind 127.0.0.1", "", 1),
        "missing required string 'orca serve --no-pairing --bind 127.0.0.1'",
    ),
    "live-read-accepts-missing-result": (
        lambda t: t.replace("jq -e -S .result", "jq -S .result"),
        "missing required string 'jq -e -S .result'",
    ),
    "setup-before-step-0": (
        lambda t: t.replace(
            "## Steps\n", "## Steps\n\nenv -i $ENVV orca repo add --path x\n", 1
        ),
        "comes before Step 0",
    ),
    "steps-before-guard": (
        _swap_guard_and_steps,
        "guard commands do not come before the first run-create or run-use step",
    ),
}


@pytest.mark.parametrize("case", sorted(PROCEDURE_MUTATIONS))
def test_procedure_check_fails_when_content_removed(case, tmp_path, monkeypatch):
    mutate, message = PROCEDURE_MUTATIONS[case]
    real = PROCEDURE_PATH.read_text(encoding="utf-8")
    _check_procedure(real)
    mutated = mutate(real)
    assert mutated != real
    _point(tmp_path, monkeypatch, "PROCEDURE_PATH", mutated)
    with pytest.raises(AssertionError, match=re.escape(message)):
        _check_procedure(PROCEDURE_PATH.read_text(encoding="utf-8"))


RESULT_MUTATIONS = {
    "pass-with-empty-disposable-id": (
        lambda t: t.replace(
            "Disposable runtime id: disposable-1", "Disposable runtime id:"
        ),
        "PASS needs a Disposable runtime id",
    ),
    "pass-with-equal-runtime-ids": (
        lambda t: t.replace(
            "Disposable runtime id: disposable-1", "Disposable runtime id: live-1"
        ),
        "different from the live one",
    ),
    "pass-with-known-live-runtime-id-as-disposable": (
        lambda t: t.replace(
            "Disposable runtime id: disposable-1",
            f"Disposable runtime id: {LIVE_RUNTIME_ID}",
        ),
        "is the known live runtime id",
    ),
    "fail-with-known-live-runtime-id-as-disposable": (
        lambda t: t.replace("Verdict: PASS", "Verdict: FAIL").replace(
            "Disposable runtime id: disposable-1",
            f"Disposable runtime id: {LIVE_RUNTIME_ID}",
        ),
        "FAIL disposable runtime id is the known live runtime id",
    ),
    "unknown-verdict-maybe": (
        lambda t: t.replace("Verdict: PASS", "Verdict: MAYBE"),
        "is not one of",
    ),
    "live-run-id-in-result": (
        lambda t: t + "\nrun_194a4f5c4a71\n",
        "appears in the result file",
    ),
}


@pytest.mark.parametrize("case", sorted(RESULT_MUTATIONS))
def test_result_check_fails_when_record_is_wrong(case, tmp_path, monkeypatch):
    mutate, message = RESULT_MUTATIONS[case]
    filled = _filled_result(RESULT_PATH.read_text(encoding="utf-8"))
    _check_result(filled)
    mutated = mutate(filled)
    assert mutated != filled
    _point(tmp_path, monkeypatch, "RESULT_PATH", mutated)
    with pytest.raises(AssertionError, match=re.escape(message)):
        _check_result(RESULT_PATH.read_text(encoding="utf-8"))


def test_filled_result_ignores_the_current_header_values():
    # A maintainer who records a real result must not turn the negative cases red.
    real = RESULT_PATH.read_text(encoding="utf-8")
    recorded = real.replace("Disposable runtime id:\n", "Disposable runtime id: abc\n")
    recorded = recorded.replace("Verdict: NOT RUN", "Verdict: INCONCLUSIVE")
    assert _filled_result(recorded) == _filled_result(real)


def test_contract_check_fails_when_clause_removed(tmp_path, monkeypatch):
    real = CONTRACT_PATH.read_text(encoding="utf-8")
    mutated = real.replace(SECOND_RUN_CLAUSE, "")
    assert mutated != real
    _point(tmp_path, monkeypatch, "CONTRACT_PATH", mutated)
    with pytest.raises(AssertionError, match="no longer names the disposable"):
        _check_contract_link(CONTRACT_PATH.read_text(encoding="utf-8"))
