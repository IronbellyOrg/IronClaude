"""The PR template carries the two checklist lines issue 1272 adopted (launch contexts, real-host read)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = (ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8")


def _lines_with(prefix: str) -> list[str]:
    return [line for line in TEMPLATE.splitlines() if line.startswith(prefix)]


def test_launch_contexts_line_names_results_and_evidence() -> None:
    (line,) = _lines_with("- [ ] Launch contexts:")
    for word in (
        "LC- row",
        "`works`",
        "`not run`",
        "issue #N",
        "`not applicable`",
        "evidence",
    ):
        assert word in line, f"launch contexts line lacks {word!r}: {line}"


def test_real_host_line_asks_for_a_read_only_run_with_output() -> None:
    (line,) = _lines_with(
        "- [ ] Any changed command that reads live Orca or ledger data"
    )
    for word in ("read-only", "real host", "output pasted", "not applicable"):
        assert word in line, f"real-host line lacks {word!r}: {line}"
