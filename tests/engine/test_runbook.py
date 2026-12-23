"""The sweep engine runbook (issue 1347, Task 2) gives only options that ``engine tick`` really has.

The runbook is text for a person; this test ties the cron lines it quotes to the command in
``engine/cli.py`` so a renamed or removed option fails here, not at the live cutover.
"""

from __future__ import annotations

import json
import re
import shlex
import time
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.coord_watch.policy import WATCH_SEND
from superclaude.cli.coord_watch.send import send_wake
from superclaude.cli.engine import orca, registry
from superclaude.cli.engine.allowlist import ArgvRejected, check
from superclaude.cli.engine.cli import tick_command
from superclaude.cli.engine.contract import ModuleContext

RUNBOOK = (
    Path(__file__).resolve().parents[2] / "docs/developer-guide/sweep-engine-runbook.md"
)


GUIDE = Path(__file__).resolve().parents[2] / "docs/developer-guide/sweep-engine.md"


def fenced_block(text: str, info: str) -> str:
    """The body of the one fenced block whose info string is ``info``."""
    found = re.findall(rf"^```{re.escape(info)}\n(.*?)^```$", text, re.S | re.M)
    assert len(found) == 1, f"expected one {info!r} block, found {len(found)}"
    return found[0].strip()


def tick_options(line: str) -> list[str]:
    """The ``--option`` tokens that follow ``engine tick`` in one cron line."""
    after = line.split("engine tick", 1)[1]
    return re.findall(r"(?<!\S)(--[a-z][a-z-]*)", after.split(">>", 1)[0])


def command_options(command) -> set[str]:
    return {
        opt for param in command.params for opt in param.opts if opt.startswith("--")
    }


def unknown_options(line: str, available: set[str]) -> set[str]:
    return set(tick_options(line)) - available


def test_the_runbook_lines_use_only_options_engine_tick_has():
    text = RUNBOOK.read_text(encoding="utf-8")
    available = command_options(tick_command)
    for info in ("cron-stage-one", "cron-stage-two"):
        assert unknown_options(fenced_block(text, info), available) == set(), info


def test_stage_one_limits_the_tick_to_the_sweep_module_and_stage_two_does_not():
    text = RUNBOOK.read_text(encoding="utf-8")
    one = fenced_block(text, "cron-stage-one")
    two = fenced_block(text, "cron-stage-two")
    assert "--module sweep" in one
    assert "--module" not in two
    assert "--root" in tick_options(one) and "--root" in tick_options(two)


def test_the_module_named_in_stage_one_is_a_registered_tick_module():
    one = fenced_block(RUNBOOK.read_text(encoding="utf-8"), "cron-stage-one")
    name = re.search(r"--module (\S+)", one).group(1)
    ticking = {
        spec.name for spec in registry.modules() if spec.trigger == "engine-tick"
    }
    assert name in ticking


def workspace_section(text: str) -> str:
    """The text of the ``## Workspace cron line`` section, up to the next ``## `` heading."""
    found = re.search(r"^## Workspace cron line\n(.*?)(?=^## )", text, re.S | re.M)
    assert found, "no 'Workspace cron line' section"
    return found.group(1)


def test_the_workspace_line_uses_only_options_engine_tick_has_and_keeps_the_sweep_limit():
    text = RUNBOOK.read_text(encoding="utf-8")
    line = fenced_block(text, "cron-workspace")
    assert unknown_options(line, command_options(tick_command)) == set()
    assert "--workspace" in tick_options(line) and "--root" not in tick_options(line)
    assert (
        "--module sweep" in line
    )  # the stage-one limit stays until the owner's go wake


def test_the_workspace_section_names_the_capability_check_the_fallback_and_the_rollout():
    section = workspace_section(RUNBOOK.read_text(encoding="utf-8"))
    assert "superclaude engine tick --help" in section  # the check the template makes
    assert (
        "--root ${HOME}/.aidev/engine-root" in section
    )  # the old line stays the fallback
    assert "`mkdir -p`" in section and "drops that `mkdir -p` only when" in section
    assert (
        "Rollout order" in section and "Rollback: revert the template change" in section
    )
    assert "separate pull request" in section
    for folder in (
        "orchestrator-sandbox",
        "rehearsal-release-testing-20261216",
        "run-evidence",
    ):
        assert folder in section
    assert "~/.aidev/engine-exclude" in section


def test_the_workspace_section_asks_for_no_edit_outside_this_repository():
    section = workspace_section(RUNBOOK.read_text(encoding="utf-8"))
    assert "this runbook neither creates nor edits it" in section
    assert "makes no change there" in section


RUN_ID = "run_0123456789ab"


def runbook_argv(info: str) -> list[str]:
    """The argv words (without the ``orca`` command) of one fenced block, with a real-looking Run id."""
    block = fenced_block(RUNBOOK.read_text(encoding="utf-8"), info)
    words = shlex.split(block.replace("<scratch-run-id>", RUN_ID))
    assert words[0] == "orca"
    return words[1:]


def test_the_x006_send_block_is_the_wake_send_template():
    argv = runbook_argv("x006-send")

    check(WATCH_SEND, argv)  # raises when the block is not the one allowed template
    # the block names the fixed sender: without --from Orca refuses a send from cron (X-006)
    assert argv[argv.index("--from") + 1] == "coord-watch" and argv.count("--from") == 1
    payload = json.loads(argv[argv.index("--payload") + 1])
    assert payload["source"] == "coord-watch" and payload["version"] == 1
    assert argv[argv.index("--body") + 1].splitlines()[0].startswith("[SWEEP-CHANGE]")


def test_the_x006_wrong_handle_variant_is_outside_the_template(tmp_path):
    with pytest.raises(ArgvRejected):
        check(WATCH_SEND, runbook_argv("x006-wrong-from"))


def test_the_runbook_block_and_the_real_send_use_the_same_options(
    monkeypatch, tmp_path
):
    seen = []
    monkeypatch.setattr(
        orca, "orca_runner", lambda a: seen.append(a) or (0, '{"ok":true}')
    )
    ctx = ModuleContext(
        now=datetime.now(timezone.utc),
        deadline=time.monotonic() + 100,
        root=tmp_path,
        state_dir=tmp_path,
        params={},
    )

    send_wake(ctx, RUN_ID, "s", "[SWEEP-CHANGE] x", {"source": "coord-watch"})

    def options(argv):
        return [w for w in argv if w.startswith("--")]

    assert options(seen[0]) == options(runbook_argv("x006-send"))
    assert seen[0][:2] == runbook_argv("x006-send")[:2]
    block = runbook_argv(
        "x006-send"
    )  # the sender name is the same word in the block and the send
    assert seen[0][seen[0].index("--from") + 1] == block[block.index("--from") + 1]


def test_the_check_fails_when_the_module_option_is_removed_from_the_command():
    text = RUNBOOK.read_text(encoding="utf-8")
    without_module = command_options(tick_command) - {"--module"}
    assert unknown_options(fenced_block(text, "cron-stage-one"), without_module) == {
        "--module"
    }


# --- the guide and the runbook say the same thing about the dated host record (issue 1347, Task 14) ---


def lines_of(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def test_the_guide_and_the_runbook_give_one_x006_answer_for_the_wake_send():
    guide = GUIDE.read_text(encoding="utf-8")
    [row] = [x for x in lines_of(RUNBOOK) if x.startswith("| X-006 |")]
    assert "**Met on 2026-12-14" in row  # the runbook's dated record
    assert not re.search(
        r"has to be (re-run|run again)", guide
    )  # the guide no longer asks again
    [fu7] = [x for x in lines_of(GUIDE) if x.startswith("| FU-7 |")]
    [item3] = [
        x for x in lines_of(GUIDE) if x.startswith("3. **The live send check (X-006)")
    ]
    for text in (fu7, item3):
        assert "met on 2026-12-14" in text
    # the ask send (`--from ask-relay`) is a different check: still unrun, and issue 1399's
    for text in (fu7, item3):
        assert "--from ask-relay" in text and "not been run" in text
    assert "1399" in item3 or "1399" in fu7


def test_the_runbook_promises_no_decision_wake_at_the_first_seed():
    runbook = RUNBOOK.read_text(encoding="utf-8")
    assert not re.search(r"bootstrap`? wake that lists", runbook)
    assert not re.search(r"first seed of the watcher sends", runbook)
    [row] = [x for x in lines_of(RUNBOOK) if x.startswith("| Wake enabled (G3) |")]
    assert "design decision for the owner" not in row  # the owner answered: fix it
    assert "that seeds the watcher sends no wake" in runbook


def test_the_workspace_line_text_does_not_say_the_sweep_limit_stays_for_good():
    section = workspace_section(RUNBOOK.read_text(encoding="utf-8"))
    assert "`--module sweep` stays" not in section
    assert "`--module coord_watch`" in section and "`asks`" in section


STAGE_DATES = {("one", "2026-12-14"), ("two", "2026-12-15")}


def stage_install_dates(path: Path) -> set[tuple[str, str]]:
    text = path.read_text(encoding="utf-8")
    return set(
        re.findall(
            r"stage (one|two)(?: was)? installed on (\d{4}-\d\d-\d\d)", text, re.I
        )
    )


def test_the_guide_and_the_runbook_agree_on_the_dates_they_state():
    assert stage_install_dates(RUNBOOK) == STAGE_DATES
    assert stage_install_dates(GUIDE) == STAGE_DATES
    for path in (GUIDE, RUNBOOK):
        # "since" or "from" a date says a state still holds; the host record dates installs only
        assert not re.search(r"(since|from) 2026-12-15", path.read_text("utf-8")), path


def test_each_guide_line_on_the_unseeded_day_also_says_it_has_since_seeded():
    lines = [
        x
        for x in lines_of(GUIDE)
        if re.search(r"had not seeded|not seeded that day", x)
    ]
    assert lines  # the dated record stays
    for line in lines:
        assert "has since seeded" in line and '"Cutover live"' in line, line[:80]


# --- the cutover rows and the live line form (issue 1347, Task 15) ---

CUTOVER_GATES = (
    "D-1",
    "Stage-two line form",
    "Q-D1",
    "Pull-request limit",
    "LC4",
    "LC8",
    "LC9",
    "Live no-change chat check",
    "Cutover live",
    "Inbox source",
)


def gate_row(gate: str) -> str:
    """The one results-table row of ``gate``; two rows (a duplicate) or none fail the test."""
    rows = [x for x in lines_of(RUNBOOK) if x.startswith(f"| {gate} |")]
    assert len(rows) == 1, f"expected one {gate!r} row, found {len(rows)}"
    return rows[0]


def test_each_cutover_gate_and_the_x006_answer_has_exactly_one_row():
    for gate in ("X-006", *CUTOVER_GATES):
        gate_row(gate)


def test_the_lc4_row_holds_a_date_and_the_word_reported_and_claims_no_observation():
    row = gate_row("LC4")
    assert "2026-12-21" in row and re.search(r"[Rr]eported by the coordinator", row)
    assert "msg_a18fd77f4b1d" in row and "[SWEEP-CHANGE] 554d909ba82baca3" in row
    assert "100+ `new_row` lines" in row
    assert "not observed by the agent" in row
    assert "No wake was sent" not in row  # the Task 14 present-tense claim is replaced


def test_the_lc8_row_is_reported_by_the_coordinator_and_replaces_the_not_run_row():
    row = gate_row("LC8")
    assert "2026-12-21" in row and re.search(r"[Rr]eported by the coordinator", row)
    assert "not part of the go" not in row
    assert "in-chat" in row and "retired" in row


def test_the_lc9_row_is_not_run_and_holds_its_pass_condition():
    row = gate_row("LC9")
    assert "Not run" in row and "725" in row
    assert "crontab -l" in row and "success" in row and "engine line" in row
    assert "restart" in row


def test_the_q_d1_row_says_a_new_row_in_a_terminal_ask_stays_frozen_for_the_relay():
    row = gate_row("Q-D1")
    assert "frozen" in row and "terminal ask" in row and "ask relay" in row


def test_the_stage_two_line_form_row_names_whether_asks_runs():
    row = gate_row("Stage-two line form")
    assert "no `--module` flag" in row and "`asks`" in row and "runs" in row
    assert "`--module coord_watch`" in row and "stop" in row
    assert "1399" in row and "--from ask-relay" in row and "unrun" in row


def test_the_pull_request_limit_row_records_an_exact_limit_result_as_unscanned():
    row = gate_row("Pull-request limit")
    assert "PR_LIST_LIMIT" in row and "300" in row
    assert "exactly" in row and "unscanned" in row
    # the merged pull request check moved to issue 1593 (owner ruling of 2026-12-22): no pr_gone wake
    assert "1593" in row and "no `pr_gone` wake" in row


def test_the_d1_row_records_its_read_only_run_and_the_chat_check_is_not_run():
    row = gate_row(
        "D-1"
    )  # run read-only on 2026-12-22: date, source, files read, output
    assert "**Run read-only**" in row and "2026-12-22" in row
    assert re.search(r"Source: that run", row) and "latest.json" in row
    assert "watch.json" in row or "coord_watch/" in row
    assert re.search(r"\b\d+ baseline ids were not in the newest scan", row)
    assert "Not run" in gate_row("Live no-change chat check")
    block = fenced_block(RUNBOOK.read_text(encoding="utf-8"), "d1-seed-input")
    for line in block.splitlines():
        assert line.split()[0] in {"jq", "comm", "printf"}, line
    assert " > " not in block and ">>" not in block  # nothing is written


def test_the_d1_entry_describes_the_commands_and_the_seed_as_the_code_does():
    text = RUNBOOK.read_text(encoding="utf-8")
    # the second command prints observed_at and scope; the first prints the root key
    assert "The second command below shows `observed_at` and `scope`" in text
    assert "The first command below shows `observed_at`" not in text
    # the first seed reads no baseline (it only writes one); later ticks compare
    assert "the first seed itself reads no baseline, it only writes one" in text
    assert "what the seed would treat as gone" not in text
    # the last command needs bash and a resolved path
    assert "Run the sequence in bash" in text and "every symbolic link resolved" in text


def test_every_cutover_row_says_its_date_its_source_and_its_status():
    for gate in CUTOVER_GATES:
        row = gate_row(gate)
        assert re.search(r"2026-12-2[123]", row), gate  # its date
        assert re.search(
            r"[Rr]eported by the coordinator|Not run|Default of the plan|Run read-only|Read on the host",
            row,
        ), gate  # what it is
        assert re.search(r"[Ss]ource", row), gate


def test_the_cutover_live_row_keeps_what_was_read_apart_from_what_was_reported():
    row = gate_row("Cutover live")
    assert "**Read on the host, read-only, on 2026-12-23" in row
    assert "**Reported by the coordinator, not observed" in row
    read, reported = row.split("**Reported by the coordinator, not observed", 1)
    assert "no `--module` flag" in read and "seeded: true" in read
    assert "Coordinator/.venv/bin/superclaude" in read
    assert "/usr/local/bin/superclaude" in read
    assert "2026-12-21" in reported and "03:32Z" in reported
    assert "2027-01-06" in reported and "supersedes" in reported


def test_the_lc4_row_adds_the_later_wakes_and_their_limits():
    row = gate_row("LC4")
    assert "hand tick" in row and "261, 265, 273 and 275" in row
    for event in ("873423d889fd6e6d", "895248cecdf8001e", "d3acbbf8374ce81e"):
        assert event in row
    assert "received and handled" in row and "does not contain" in row
    assert "`pending: null`" in row and "`send_refusals: 0`" in row


def test_the_lc8_row_names_the_session_cron_that_was_deleted():
    row = gate_row("LC8")
    assert "`7fb6a11c`" in row and "run notes line 65" in row


def test_the_stage_two_line_form_row_holds_a_reading_and_no_longer_a_default():
    row = gate_row("Stage-two line form")
    assert "**Read on the host, read-only, on 2026-12-23" in row
    assert "not a reading of the host line" not in row


def test_the_inbox_source_row_says_it_is_unscanned_and_what_stops_with_it():
    row = gate_row("Inbox source")
    assert "`unscanned`" in row and "no_active_sender_terminal" in row
    assert "`inbox_new`" in row and "refused-report notice" in row
    assert "Not fixed" in row


def test_the_runbook_names_the_proof_commands_and_who_performs_the_host_steps():
    text = RUNBOOK.read_text(encoding="utf-8")
    assert "`crontab -l`" in text and "`superclaude engine status" in text
    assert "engine tick" in text  # the engine line itself
    assert re.search(
        r"the coordinator, not a worker, performs the host steps under the owner's typed go",
        text,
    )


def test_a_dated_row_says_what_its_record_covers_not_a_whole_day():
    text = RUNBOOK.read_text(encoding="utf-8")
    assert "on that day the watcher" not in text
    assert "the watcher had not seeded on 2026-12-15" not in text
    assert "ticks recorded" in gate_row("Wake enabled (G3)")
