"""`/sc:decide` dispatch by configuration (issue 917, plan 2 Task 7).

Enforcement type: the skill is text a model follows, so most checks here pin that text. Where a
rule is about data (the configuration a request runs, the help-probe, the status mapping, the
source rule, the reconciliation calls), the test applies the rule as written to example data and
checks the parts that code already decides against the real code. No model is called.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import resolve as rs

from .test_model_alias_policy import SRC

SKILL = SRC / "skills" / "sc-decide-protocol" / "SKILL.md"
COMMAND = SRC / "commands" / "decide.md"
TOO_OLD = "installed CLI too old: run the install step"


def text() -> str:
    return SKILL.read_text(encoding="utf-8")


def table(header: str) -> list[list[str]]:
    """The rows of the markdown table whose header line starts with `header`."""
    lines = text().splitlines()
    start = next(i for i, ln in enumerate(lines) if ln.startswith(header))
    rows = []
    for ln in lines[start + 2 :]:
        if not ln.startswith("|"):
            break
        rows.append([cell.strip() for cell in ln.strip("|").split("|")])
    return rows


def request(tmp_path, **over):
    out = {
        "schema": "decide-request/1",
        "run_id": "20261223T100000Z-synthetic",
        "output_dir": str(tmp_path / "run"),
        "repo": "IronbellyOrg/IronClaude",
        "decisions": [
            {
                "id": "d1",
                "question": "Red or blue?",
                "options": [{"id": "o1", "text": "Red"}],
            }
        ],
    }
    out.update(over)
    return out


# ---- which configuration runs (AC1) ----


def test_free_text_with_neither_flag_runs_standard(tmp_path):
    assert "free text with neither writes no `config`" in text()
    assert "without both, `standard`" in text()
    assert "**`v0`, `quick-t3`, `standard` and `deep` run.**" in text()
    assert contract.resolve_config_depth(request(tmp_path)) == ("standard", "standard")
    # the skill names exactly the refused configurations and quotes the refusal itself
    for name in contract.NOT_READY:
        assert f"`{name}`" in text().split("## Steps")[0], name
    refusal = contract.switched_off(request(tmp_path, config=contract.NOT_READY[0]))
    assert refusal.split("; ", 1)[1] in text()


def test_the_config_flag_writes_config_and_v0_runs_the_baseline_prompt(tmp_path):
    body = text()
    assert "--config <name>" in body
    assert "`config` or `depth` only when the arguments gave it" in body
    assert contract.resolve_config_depth(request(tmp_path, config="v0"))[0] == "v0"
    (row,) = [r for r in table("| `config` |") if r[0] == "`v0`"]
    assert "v0-prompt.md" in row[1] and "used as written" in row[1]


def test_a_request_file_naming_v0_passes_intake_and_resolves_to_v0(tmp_path):
    path = tmp_path / "request.json"
    path.write_text(json.dumps(request(tmp_path, config="v0")))
    out = CliRunner().invoke(
        main, ["review", "decide", "intake", "--request", str(path)]
    )
    assert out.exit_code == 0, out.output
    assert contract.resolve_config_depth(json.loads(path.read_text()))[0] == "v0"


def test_a_config_and_depth_that_disagree_exit_2_at_intake(tmp_path):
    path = tmp_path / "request.json"
    path.write_text(json.dumps(request(tmp_path, config="deep", depth="quick")))
    out = CliRunner().invoke(
        main, ["review", "decide", "intake", "--request", str(path)]
    )
    assert out.exit_code == 2
    assert "`intake` exits 2 when `config` and `depth` disagree" in text()


def dispatch_rows() -> dict[str, str]:
    """Every configuration named in the table's first column, with the path it takes."""
    found = {}
    for first, path in table("| `config` |"):
        for name in first.split(","):
            found[name.strip().strip("`")] = path
    return found


def test_every_configuration_of_the_contract_but_the_eval_only_worker_is_dispatched():
    rows = dispatch_rows()
    assert set(rows) == (set(contract.CONFIG_DEPTH) - {"quick-worker-tier2"}) | {"v0"}


@pytest.mark.parametrize("config", sorted(rs.CONFIG_PANEL))
def test_panel_configurations_take_the_quick_path_or_the_full_pipeline(config):
    path = dispatch_rows()[config]
    if config in rs.FULL_PIPELINE:
        assert "full pipeline" in path and "refs/stages.md" in path
    else:
        assert "Quick and direct path" in path


@pytest.mark.parametrize("config", sorted(rs.DIRECT_SEATS))
def test_direct_configurations_take_the_direct_route(config):
    assert "direct route" in dispatch_rows()[config]


def test_the_quick_path_runs_the_two_sub_steps_around_the_seat_calls():
    body = text()
    prepare = body.index("quick-run --prepare --request <path>")
    finish = body.index("quick-run --finish <seat outputs folder> --request <path>")
    assert prepare < finish
    assert "Agent with `subagent_type` = `agent`, no `model`" in body
    assert "review decide preflight --request <path>" in body


def test_the_command_offers_the_three_flags_and_the_new_default():
    command = COMMAND.read_text(encoding="utf-8")
    for needle in (
        "--depth quick|standard|deep",
        "--config <name>",
        "--request <absolute path",
    ):
        assert needle in command
    assert "free text runs `standard`" in command
    assert "`v0`, `quick-t3`, `standard` and `deep` run" in command


# ---- the installed command probe (AC2) ----


def listed_names(help_output: str) -> list[str]:
    body = help_output.split("Commands:")[1] if "Commands:" in help_output else ""
    return [ln.split()[0] for ln in body.splitlines() if ln.strip()]


def probe(exit_code: int, help_output: str) -> str | None:
    """The skill's probe as written: the message to report, or None to go on."""
    if exit_code != 0 or "contract" not in listed_names(help_output):
        return TOO_OLD
    return None


def test_the_skill_carries_the_probe_and_the_message():
    body = text()
    assert "superclaude review decide --help" in body and TOO_OLD in body
    assert 'exits 2, "No such command"' in body and "lack `contract`" in body


OLD_HELP = (
    "Usage: superclaude review decide\n\nCommands:\n  eval\n  finalize\n  intake\n"
)


def test_a_help_output_that_lacks_contract_is_reported_as_too_old():
    assert probe(0, OLD_HELP) == TOO_OLD
    assert probe(2, "Error: No such command 'decide'.") == TOO_OLD


def test_the_real_help_passes_the_probe_while_commands_are_still_stubs():
    out = CliRunner().invoke(main, ["review", "decide", "--help"])
    assert probe(out.exit_code, out.output) is None


# ---- the return contract of a worker run (AC3) ----

MAPPING = [
    ("READY (exit 0)", "`succeeded`"),
    ("PARTIAL (exit 20)", "`partial`"),
    ("EMPTY (exit 21)", "`failed`, with `reason: empty`"),
    ("exit 1 or 22", "`failed`"),
    ("usage error (exit 2)", "`failed`"),
    ("state AWAITING_OWNER", "`blocked`, with `blocked_question`"),
]


@pytest.mark.parametrize("outcome,status", MAPPING)
def test_each_run_outcome_maps_to_its_worker_status(outcome, status):
    rows = dict((r[0], r[1]) for r in table("| Run outcome |"))
    assert rows[outcome] == status


def test_the_mapping_uses_the_four_worker_statuses_and_nothing_else():
    statuses = {r[1].split(",")[0].strip("`") for r in table("| Run outcome |")}
    assert statuses == {"succeeded", "partial", "failed", "blocked"}
    assert len(table("| Run outcome |")) == len(MAPPING)


def test_the_return_contract_has_its_keys_and_never_overwrites_a_file():
    body = text()
    for key in (
        "worker_contract_version",
        "worker_status",
        "command",
        "report_path",
        "artifacts",
        "blocked_question",
        "reason",
    ):
        assert f"`{key}`" in body, key
    assert "`test -e` and `test -L` of that path both fail" in body


# ---- the reconciliation calls (AC5) ----

CANNED = {
    "decisions": [
        {"id": "d2", "agent": "decide-seat-glm-5-4", "brief": "invented brief two"},
        {"id": "d5", "agent": "decide-seat-glm-5-4", "brief": "invented brief five"},
    ]
}


def reconciliation_calls(reconcile_needed: dict) -> list[tuple[str, str]]:
    """The skill's rule as written: one call per entry, with that entry's seat."""
    return [(e["agent"], e["id"]) for e in reconcile_needed["decisions"]]


def test_one_reconciliation_call_per_differing_decision_never_one_per_seat(tmp_path):
    path = tmp_path / "reconcile-needed.json"
    path.write_text(json.dumps(CANNED))
    calls = reconciliation_calls(json.loads(path.read_text()))
    assert [d for _, d in calls] == ["d2", "d5"]  # two differing decisions, two calls
    body = text()
    assert "On exit 3 read `<output_dir>/reconcile-needed.json`" in body
    assert "exactly one reconciliation call per entry" in body
    assert "never one call per seat, never a call that counts seats" in body
    assert "--reconciled <output_dir>/reconciled --request <path>` once" in body


def reply_file(output_dir: str, position: int) -> str:
    """The skill's rule as written: a reply file is named by the entry's position only."""
    return f"{output_dir}/reconciled/{position}.json"


def test_a_reply_file_is_never_named_from_the_request_and_links_are_checked():
    body = text()
    assert "`<output_dir>/reconciled/<n>.json`" in body
    assert (
        "entry's position in the list (1, 2, ...), never a name taken from the request"
        in body
    )
    assert "stop if `test -L` finds a link at that folder or file" in body
    assert "(stop if `test -L` finds a link there)" in body  # the seat reply file
    assert "reconciled/<id>" not in body
    hostile = {"decisions": [{"id": "../../../escaped", "agent": "a", "brief": "b"}]}
    paths = [reply_file("/run", i + 1) for i, _ in enumerate(hostile["decisions"])]
    assert paths == ["/run/reconciled/1.json"]


def step_five() -> str:
    (line,) = [ln for ln in text().splitlines() if ln.startswith("5. ")]
    return line


def source_rule() -> str:
    """The quoted rule of step 5, the text every seat prompt starts with."""
    return step_five().split('**Source rule**: "')[1].split('"')[0]


def bullet(command: str) -> str:
    (line,) = [
        ln for ln in text().splitlines() if ln.startswith("- ") and command in ln
    ]
    return line


def test_every_seat_prompt_carries_the_one_source_rule(tmp_path):
    repo, worktree = tmp_path / "repo", tmp_path / "wt"
    filled = source_rule().replace("<repo>", str(repo)).replace("<root>", str(worktree))
    assert f"File names in it start from `{worktree}`" in filled
    assert "<root>" not in filled and "<repo>" not in filled
    assert text().count("Read a named source only when") == 1
    for command in ("quick-run --prepare", "quick-run --finish"):
        assert "the source rule of step 5, both folders filled in" in bullet(command)
    assert "every seat prompt that carries a brief, on every path, starts with it" in (
        step_five()
    )


# ---- origin.worktree as the root for a question's sources (AC5) ----


def root_of(repo: Path, worktree: Path | None) -> Path:
    """The skill's step 5 as written: the folder relative file names start from."""
    if worktree is None:
        return repo
    if (
        not worktree.is_absolute()
        or any(c in str(worktree) for c in "\"'$`\\\r\n")
        or not (worktree / ".git").exists()
        or worktree in (Path("/"), Path.home())
    ):
        raise ValueError(f"origin.worktree is not a usable checkout: {worktree}")
    return worktree


def allowed(source: str | Path, repo: Path, worktree: Path | None) -> bool:
    root = root_of(repo, worktree)
    real = (root / source).resolve()
    return any(real.is_relative_to(r.resolve()) for r in (repo, root))


def test_the_skill_states_the_worktree_rule_and_keeps_the_output_in_output_dir():
    line = step_five()
    assert "the request's `origin.worktree` when the request has one" in line
    assert "a folder that holds a `.git` entry" in line
    assert "neither `/` nor a home folder" in line
    assert "never use `<repo>` in its place" in line
    assert "the run's output stays in `output_dir`" in line.lower()


def checkout(folder: Path) -> Path:
    folder.mkdir()
    (folder / ".git").write_text("gitdir: elsewhere\n")
    return folder


def test_a_source_inside_the_worktree_is_read_and_one_outside_both_roots_is_refused(
    tmp_path,
):
    repo, other = tmp_path / "repo", tmp_path / "other"
    worktree = checkout(tmp_path / "wt")
    repo.mkdir()
    other.mkdir()
    for folder in (repo, worktree, other):
        (folder / "cited.md").write_text("invented")
    assert allowed(worktree / "cited.md", repo, worktree)
    assert allowed("cited.md", repo, worktree)
    assert allowed(repo / "cited.md", repo, worktree)
    assert not allowed(other / "cited.md", repo, worktree)
    (worktree / "link.md").symlink_to(other / "cited.md")
    assert not allowed(worktree / "link.md", repo, worktree)


def test_a_relative_name_is_looked_up_in_the_worktree_and_never_in_the_repo(tmp_path):
    repo, worktree = checkout(tmp_path / "repo"), checkout(tmp_path / "wt")
    for folder, words in ((repo, "stale copy"), (worktree, "worktree copy")):
        (folder / "docs").mkdir()
        (folder / "docs" / "x.md").write_text(words)

    def lookup() -> str | None:
        found = root_of(repo, worktree) / "docs/x.md"
        return found.read_text() if found.is_file() else None

    assert lookup() == "worktree copy"
    (worktree / "docs" / "x.md").unlink()
    assert lookup() is None
    assert "do not look for it in another folder" in source_rule()


def test_an_unusable_worktree_stops_the_run(tmp_path, monkeypatch):
    repo, loose = tmp_path / "repo", tmp_path / "loose"
    repo.mkdir()
    loose.mkdir()
    home = checkout(tmp_path / "home")
    monkeypatch.setenv("HOME", str(home))
    for bad in (loose, Path("/"), home, checkout(tmp_path / "wt$(x)")):
        with pytest.raises(ValueError, match="not a usable checkout"):
            root_of(repo, bad)
    assert root_of(repo, None) == repo


def test_smoke_status_and_report_path_wording():
    preflight = bullet("review decide preflight")
    assert "When the printed `state` is `smoke-needed`" in preflight
    assert '`{"calls": [{"picker_id", "agent_id"}]}`' in preflight
    assert "is `unknown` and fails the check" in preflight
    assert "never write a served model into the file" in preflight
    assert "wc -l" not in text() and "proxy.log" not in text()
    assert (
        "the path of `<output_dir>/result.json`, or null when none was written"
        in text()
    )
