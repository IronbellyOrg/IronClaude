"""The proof note for the coordinator: its two command lines, its sections and its table."""

import subprocess

import pytest
import run

PROOF_RUN = "uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J1 --live"
REPAIR_RUN = PROOF_RUN + " --seed-defect --cap-usd 60"
PROOF_RUN += " --cap-usd 30"


def test_the_note_holds_the_command_lines_the_sections_and_the_table_row():
    text = (run.SUITE / "PROOF.md").read_text(encoding="utf-8")
    headings = [line for line in text.splitlines() if line.startswith("## ")]
    assert headings[0] == "## In plain words"
    assert {"## If the workflow fails J1", "## If review 1 passes the seeded plan"} <= set(headings)
    assert f"`{PROOF_RUN}`" in text and f"`{REPAIR_RUN}`" in text
    assert "| J1 repaired |" in text and "watched, not walled in" in text


@pytest.mark.parametrize(("line", "seed"), [(PROOF_RUN, False), (REPAIR_RUN, True)])
def test_the_argument_parser_accepts_every_option_of_the_command_lines(monkeypatch, line, seed):
    given = {}

    def run_job(job, fault, arm, repeat, live, **more):
        given.update(more, job=job, live=live)
        return "a run folder"

    monkeypatch.setattr(run, "run_job", run_job)
    monkeypatch.setattr(run.subprocess, "run", lambda argv, **more: subprocess.CompletedProcess(argv, 0, stdout="abc123\n"))
    assert run.main(line.split("run.py ")[1].split()) == 0
    assert (given["job"], given["live"], given["seed"], given["workflow_commit"]) == ("J1", True, seed, "abc123")
