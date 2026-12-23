"""Static tests for the /sc:worktrees command file (issue 687, source section 5).

Enforcement type: STATIC (command file text).
"""

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src/superclaude/commands/worktrees.md"

GUIDE = ROOT / "docs/user-guide/commands.md"
SCRIPT = ROOT / "scripts/worktree_cleanup.py"
OPTION_ROWS = [
    "list",
    "archive",
    "retire",
    "prune",
    "--apply",
    "--as",
    "--skip",
    "--out",
]
REASON_LABELS = [
    "oneoff",
    "abandoned",
    "cancelled",
    "detached",
    "closed-pr<N>",
    "landed-pr<N>",
]
THREE_WAY = (
    "Plain `archive` writes to the evidence repository without `--apply` and removes nothing; "
    "`archive --as` does not (it is a dry run without `--apply`); "
    "and `prune` without `--apply` writes only its local report files."
)
PERSON_ONLY = (
    "Let the coordinator or a worker pass `--as`; the coordinator route stays exactly "
    "`archive <worktree>` then `retire <worktree> --apply`"
)
SKIP_PERSON_ONLY = "Let the coordinator or a worker pass `--skip`; like `--as`, it is for a person only"
# Derived from _rule1 to _rule8 of scripts/worktree_cleanup.py; used word for word in both files.
RULES_UNDER_AS = (
    "Under `--as <label>` four rules change. "
    "Rule 1 no longer keeps a detached worktree when the label is `detached`. "
    "Rule 2 is the label: `closed-pr<N>` needs pull request N on this worktree's branch "
    "closed without merging, `landed-pr<N>` needs it merged, and the other four labels "
    "need no pull request. "
    "Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. "
    "Rule 5 no longer keeps changed tracked files or untracked files outside `.dev/`; "
    "untracked files outside `.dev/` are saved under `--as`, with the token and "
    "URL-password checks. "
    "For `retire --as` the other rules apply as written."
)
FORBIDDEN_OPTIONS = ["--force", "--yes", "--unattended"]
STOP_SENTENCE = (
    "`/sc:worktrees` runs only inside an IronClaude checkout "
    "that has `scripts/worktree_cleanup.py`"
)
RUN_LINE = (
    "uv run --no-project python scripts/worktree_cleanup.py "
    "<verb> [<worktree>] [--apply] [--out <dir>]"
)


def _text() -> str:
    return COMMAND.read_text(encoding="utf-8")


def _frontmatter() -> dict:
    head = _text().split("\n---\n", 1)[0]
    assert head.startswith("---\n")
    fields = {}
    for line in head[4:].splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def _options_first_cells() -> list[str]:
    section = _text().split("## Options", 1)[1].split("\n## ", 1)[0]
    cells = []
    for line in section.splitlines():
        if not line.startswith("| `"):
            continue
        cell = line.strip().strip("|").split("|")[0].strip().strip("`")
        cells.append(cell.split(" ")[0])
    return cells


def _section(title: str) -> str:
    text = _text()
    start = text.index(f"## {title}")
    end = text.find("\n## ", start + 1)
    return text[start:] if end == -1 else text[start:end]


def test_frontmatter_fields():
    fields = _frontmatter()
    assert fields["name"] == "worktrees"
    assert fields["version"]
    assert fields["description"]
    assert fields["category"] == "workflow"
    assert fields["complexity"]
    assert fields["mcp-servers"] == "[]"
    assert "personas" in fields
    assert (
        fields["argument-hint"]
        == '"<list|archive|retire|prune> [<worktree>] [--as <label>] [--apply] [--skip <path>] [--out <dir>]"'
    )


def test_the_sections_of_a_thin_command_are_all_there():
    text = _text()
    for title in (
        "Triggers",
        "Usage",
        "Options",
        "STOP rules",
        "Examples",
        "Outputs",
        "Boundaries",
    ):
        assert f"\n## {title}" in text, title


def test_options_table_lists_the_four_verbs_and_the_two_options():
    assert _options_first_cells() == OPTION_ROWS


def test_no_forbidden_option_is_listed_or_offered():
    cells = _options_first_cells()
    for flag in FORBIDDEN_OPTIONS:
        assert flag not in cells
        assert flag not in _text()


def test_the_stop_sentence_for_outside_a_checkout_is_exact():
    stop = _section("STOP rules")
    assert f'print "{STOP_SENTENCE}" and stop, running nothing' in stop
    assert "git rev-parse --show-toplevel" in stop
    assert "usage block" in stop and "running nothing" in stop


def test_it_runs_the_script_with_the_typed_arguments_and_no_skill():
    runs = _section("What it runs")
    assert RUN_LINE in runs
    assert "No skill is activated" in runs
    assert "adding nothing" in runs
    assert "Skill sc:" not in _text()
    # a heading named Activation would make the architecture lint demand a skill folder
    assert not re.search(r"^#+\s*Activation", _text(), re.M)


def test_apply_is_passed_only_when_typed():
    text = _text()
    assert "Pass `--apply` only when the person typed it" in text
    assert "Add `--apply`, a force flag or any other flag of its own" in _section(
        "Boundaries"
    )
    assert "`list`, `retire` and `prune` are dry runs unless you type `--apply`" in text
    # plain archive writes to the evidence repo without --apply; archive --as and prune do not
    assert THREE_WAY in text
    assert "is the one verb that writes without it" not in text


def test_the_three_way_description_is_in_both_surfaces():
    guide = GUIDE.read_text(encoding="utf-8")
    section = guide.split("### `/sc:worktrees`", 1)[1].split("\n### ", 1)[0]
    for body in (_text(), section):
        assert THREE_WAY in body
        assert "is the one verb that writes without it" not in body


def test_the_rule_changes_under_as_are_one_shared_block_in_both_surfaces():
    guide = GUIDE.read_text(encoding="utf-8")
    section = guide.split("### `/sc:worktrees`", 1)[1].split("\n### ", 1)[0]
    assert RULES_UNDER_AS in _text()
    assert RULES_UNDER_AS in section


SPOOL_SAVE_RULE = (
    "A save counts at most 200 files per package, and the evidence spool is counted by "
    "owner folder: each `.dev/evidence/<owner>/` folder counts as one file, all its files "
    "are saved inside the archive and never dropped, and a `--skip` that matches a file "
    "under `.dev/evidence/` refuses the save."
)


def test_the_save_rule_counts_the_spool_by_owner_folder_in_both_surfaces():
    for body in (_text(), GUIDE.read_text(encoding="utf-8")):
        assert SPOOL_SAVE_RULE in body
        assert "A save writes at most 200 files per package" not in body
    code = SCRIPT.read_text(encoding="utf-8")
    assert "SAVE_MAX_FILES = 200" in code
    assert 'SPOOL_PREFIX = ".dev/evidence/"' in code


ARCHIVE_SAVE_SENTENCE = (
    "`archive` stops only for rules 1 to 5; under `--as` it also stops for a process "
    "inside the worktree or a failed process scan; "
    "the idle floor and pinning never block a save."
)


def test_guide_distinguishes_archive_save_from_retire_idle_and_pinning():
    guide = GUIDE.read_text(encoding="utf-8")
    section = guide.split("### `/sc:worktrees`", 1)[1].split("\n### ", 1)[0]
    assert (
        section.count(ARCHIVE_SAVE_SENTENCE) == 2
    )  # the --as row and the rules paragraph
    assert RULES_UNDER_AS in section  # the shared block stays verbatim
    code = SCRIPT.read_text(encoding="utf-8")
    assert "in use: the process scan failed" in code  # the failed scan stops a save
    assert "d.rule is not None and d.rule < 6" in code  # rules 1 to 5 stop a save


def test_the_shared_block_matches_the_script():
    """The labels and the detached skip that the block describes are in the script."""
    code = SCRIPT.read_text(encoding="utf-8")
    assert 'REASON_FIXED = ("oneoff", "abandoned", "cancelled", "detached")' in code
    assert "(closed|landed)-pr[0-9]+" in code
    assert '(wt.detached or not wt.branch) and i.reason != "detached"' in code
    assert "if i.local_commits is None:" in code
    assert "if s.changed_tracked and not i.reason:" in code
    assert "if s.untracked_outside_dev and not i.reason:" in code


def test_as_is_on_archive_and_retire_only_with_the_six_labels():
    usage = _section("Usage")
    assert "archive <worktree> [--as <label> [--apply]]" in usage
    assert "retire <worktree> [--as <label>] [--apply]" in usage
    assert "prune [--apply] [--out <dir>]" in usage and "prune [--as" not in usage
    assert "[--as <label>]" in _frontmatter()["argument-hint"]
    row = next(
        ln for ln in _section("Options").splitlines() if ln.startswith("| `--as")
    )
    for label in REASON_LABELS:
        assert f"`{label}`" in row, label
    assert "`archive` and `retire` only, never `prune` or `list`" in row
    assert "`archive --as` is a dry run until `--apply`" in row
    assert (
        "A worktree holding a nested checkout is saved by `archive --as` "
        "but still kept by `retire --as`"
    ) in row
    assert "reason a person states (--as)" in _frontmatter()["description"]
    assert "saved and removed with a stated reason" in _text()


def test_as_is_person_only_and_the_coordinator_route_is_unchanged():
    will_not = _section("Boundaries").split("**Will Not:**", 1)[1]
    assert PERSON_ONLY in will_not
    assert "The reason is typed by a person" in _section("Options")


def test_skip_is_person_only_like_as():
    will_not = _section("Boundaries").split("**Will Not:**", 1)[1]
    assert SKIP_PERSON_ONLY in will_not
    assert "archive <worktree> [--as <label> [--apply]] [--skip <path>]" in _section(
        "Usage"
    )
    guide = GUIDE.read_text(encoding="utf-8")
    section = guide.split("### `/sc:worktrees`", 1)[1].split("\n### ", 1)[0]
    assert "the coordinator or a worker never passes `--as` or `--skip`" in section


def test_no_text_says_every_verb_is_a_dry_run():
    """archive saves to the evidence repo without --apply, so "every verb is a dry run" is false."""
    files = [
        COMMAND,
        ROOT / "docs/user-guide/commands.md",
        ROOT / "src/superclaude/core/HOW-WE-WORK.md",
        ROOT / "plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md",
        ROOT / "scripts/worktree_cleanup.py",
    ]
    for path in files:
        body = path.read_text(encoding="utf-8")
        assert "Every verb is a dry run" not in body, path
        assert "every verb is a dry run" not in body, path
        assert "Verbs (a dry run unless --apply is given)" not in body, path
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    entry = changelog.split("New command: /sc:worktrees", 1)[1].split("\n### ", 1)[0]
    assert "Every verb is a dry run" not in entry
    assert "`archive` is the one verb that writes without it" in entry


def test_boundaries_and_the_worker_rule():
    text = _text()
    boundaries = _section("Boundaries")
    assert "**Will:**" in boundaries and "**Will Not:**" in boundaries
    assert "Merge anything, push to a source repo" in boundaries
    assert "Run as a dispatched worker" in boundaries
    assert "never-as-worker list in `~/.claude/WORKER-CONTRACT.md`" in text
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)


def test_the_coordinator_may_run_it_only_after_the_persons_yes():
    text = _text()
    boundaries = _section("Boundaries")
    will, will_not = boundaries.split("**Will Not:**", 1)
    yes = "the person's yes in chat for that exact worktree"
    assert f"or for the coordinator after {yes}" in text
    assert (
        "where `list` only reads and so may run before the question, "
        f"and `archive` and `retire --apply` run only after {yes}"
    ) in _section("Triggers")
    row = next(
        ln for ln in _section("Options").splitlines() if ln.startswith("| `--apply`")
    )
    assert f"when the coordinator runs `retire`, only after {yes}" in row
    assert (
        "Pass `--apply` only when the person typed it, or, for the coordinator, "
        f"only after {yes} and only with `retire`"
    ) in will
    assert (
        "Let the coordinator run `archive` or `retire --apply` before "
        f"{yes}, or run `prune` for it"
    ) in will_not
    assert "Run as a dispatched worker" in boundaries
    assert "never-as-worker list in `~/.claude/WORKER-CONTRACT.md`" in text


def test_no_source_tree_path():
    assert "src/superclaude/" not in _text()


def test_no_em_or_en_dash():
    dashes = (chr(0x2014), chr(0x2013))  # built from code points so this file has none
    for text in (_text(), Path(__file__).read_text(encoding="utf-8")):
        assert not any(d in text for d in dashes)


def test_the_command_is_thin():
    assert len(_text().splitlines()) <= 110


def test_the_run_evidence_handover_script_only_points_to_the_apply_form(tmp_path):
    script = ROOT / "docs/designs/issue-881-run-evidence-handover/archive-workspace.sh"
    assert script.is_file(), f"missing handover script {script}"
    source = script.read_text(encoding="utf-8")
    run = subprocess.run(
        ["bash", str(script)],
        cwd=tmp_path,
        env={},
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert run.returncode != 0
    for verb in ("archive", "retire"):
        form = f"/sc:worktrees {verb} <worktree> --as <label>"
        assert f"{form} --apply" in run.stdout
        # every printed form carries --apply
        assert run.stdout.count(form) == run.stdout.count(f"{form} --apply")
    assert not re.search(r"(^|[;&|]\s*)rm\s", source, re.M)
    assert "git push" not in source
    assert "git branch -D" not in source
