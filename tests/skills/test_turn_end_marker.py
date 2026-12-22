"""A skill or command that ends a turn on a person must end it with a `DECISION NEEDED:` line.

The sweep detects an ask in three shapes only: a line that starts exactly ``MARKER``, an
``AskUserQuestion`` with no result, and a Bash ``orchestration ask`` (``sweep/asks.py``). A skill
that pauses in plain prose is invisible to it, so a person is never told the session waits
(WC-20, issue 1142, U2).

The scan reads ``src/superclaude/skills/**/*.md`` and ``src/superclaude/commands/**/*.md`` (the
core docs define the contract and are not turn-ending instructions). Every line that matches a
pause pattern is a hit. A hit passes when its window, the markdown block that holds it plus the
next ``WINDOW_AFTER`` non-blank lines, holds ``MARKER`` or ``AskUserQuestion``. A marker elsewhere
in the file does not count, and fenced code is not skipped: a pause text inside a template is
exempted by name in ``EXEMPT``, never ignored by form.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from superclaude.cli.sweep.asks import MARKER

REPO = Path(__file__).resolve().parents[2]
SCAN_ROOTS = ("src/superclaude/skills", "src/superclaude/commands")
WINDOW_AFTER = 8
CASE_A = "AskUserQuestion"  # the sweep already detects a selection ask

# Kept as data: the D4 pattern, then four narrow additions (the wide union is mostly noise).
PAUSE_PATTERNS = (
    re.compile(
        r"wait (for|on) (the )?(user|approval|confirmation|response|person|owner)"
        r"|until the (user|owner|person) (approves|confirms|answers)"
        r"|approve the plan",
        re.IGNORECASE,
    ),
    re.compile(r"wait for explicit user sign-?off", re.IGNORECASE),
    re.compile(r"reply \*\*yes\*\*", re.IGNORECASE),
    re.compile(r"awaiting user", re.IGNORECASE),
    re.compile(r"stop and ask", re.IGNORECASE),
)

PENDING = "pending the skill fix of Task 16"

# `(repo-relative path, normalized hit line text)` -> why the hit is allowed without a marker in its
# window. A line number would break on every edit, so the text is the key. An empty reason and an
# entry that no longer matches any hit both fail the test.
EXEMPT: dict[tuple[str, str], str] = {
    (
        "src/superclaude/skills/ccsession-tag/README.md",
        "> Do not change any file outside `~/.claude/`. Stop and ask me if a step fails.",
    ): "case b: text the person pastes into their own session as a prompt, not a pause of a skill",
    (
        "src/superclaude/skills/sc-issue-protocol/refs/claim.md",
        '- `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand: the Full Submit go is the owner\'s Pipeline value plus an approval in the `Approved` field for that issue, only the governed agent that the coordinator starts from the handoff carries it, and a hand launch has no such go). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `worktree` with the stage `plan`: "The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement." For `full`: "It runs every step of its chain and stops after the last step (after implementation when the chain reaches Implement; a Research or Debug chain is a single step)." For `full` with `--submit`: "It commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."',
    ): "case b: the status line the claim prints about a worktree agent that waits at the plan boundary, not a pause of this skill",
    (
        "src/superclaude/skills/sc-workflow-protocol/refs/remediation.md",
        '**Open owner decision (issue 1454, rule 3).** Issue 1454 asks that the same class of blocker in two consecutive rounds hand the plan to implementation with the open items listed. That would replace the stop quoted above. Until the owner answers, the stop stays as written: row R0 escalates and `mark --review-fail` writes `review_verdict: FAIL`. The handoff is a separate option, switched off and not built. If built, it would fire only at the routing of review 3: a repeat at review 4 goes to row R1 and still writes FAIL, and issue 1444 ended on R1 with `fix_cycles: 3`. Its trigger would stay the same plan citation and the same defect, not a looser class. Its `open_items` key would turn "The ten remediation fields are additive" in `return-contract.md` into eleven.',
    ): "case b: records an open owner decision of issue 1454 (the stop stays as written until it is answered), not a pause of this skill; the decision is asked in chat by the coordinator",
    (
        "src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md",
        "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
    (
        "src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md",
        "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
    (
        "src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md",
        "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
    (
        "src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md",
        "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
}

_ITEM = re.compile(r"^\s*([-*+]|\d+[.)])\s")


@dataclass(frozen=True)
class Hit:
    path: str
    line: int  # 1-based
    text: str  # the normalized hit line
    phrase: str  # what matched
    passes: bool  # the window holds MARKER or AskUserQuestion


def normalize(line: str) -> str:
    return " ".join(line.split())


def _is_row(line: str) -> bool:
    return line.lstrip().startswith("|")


def window_of(lines: list[str], at: int) -> str:
    """The block that holds ``lines[at]`` plus the next ``WINDOW_AFTER`` non-blank lines.

    A block is a table row, a list item with its indented continuation lines, or a paragraph."""
    if _is_row(lines[at]):
        start = end = at
    else:
        start = at
        while (
            start > 0
            and lines[start].strip()
            and not _ITEM.match(lines[start])
            and lines[start - 1].strip()
            and not _is_row(lines[start - 1])
        ):
            start -= 1
        end = at
        while (
            end + 1 < len(lines)
            and lines[end + 1].strip()
            and not _ITEM.match(lines[end + 1])
            and not _is_row(lines[end + 1])
        ):
            end += 1
    after, seen = [], 0
    for line in lines[end + 1 :]:
        after.append(line)
        seen += bool(line.strip())
        if seen >= WINDOW_AFTER:
            break
    return "\n".join(lines[start : end + 1] + after)


def scan(root: Path = REPO) -> list[Hit]:
    """Every pause-pattern hit under the scan roots of ``root``, sorted by path and line."""
    hits: list[Hit] = []
    for sub in SCAN_ROOTS:
        for path in sorted((root / sub).rglob("*.md")):
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
            rel = path.relative_to(root).as_posix()
            for index, line in enumerate(lines):
                match = next((m for p in PAUSE_PATTERNS if (m := p.search(line))), None)
                if match is None:
                    continue
                window = window_of(lines, index)
                hits.append(
                    Hit(
                        rel,
                        index + 1,
                        normalize(line),
                        match.group(0),
                        MARKER in window or CASE_A in window,
                    )
                )
    return sorted(hits, key=lambda h: (h.path, h.line))


def problems(hits: list[Hit], exempt: dict[tuple[str, str], str]) -> list[str]:
    """Failure lines: an unlisted hit without a marker, an empty reason, a stale exemption."""
    found = []
    keys = {(h.path, h.text) for h in hits}
    for key, reason in exempt.items():
        if not reason or not reason.strip():
            found.append(f"EXEMPT entry has an empty reason: {key[0]}: {key[1]!r}")
        if key not in keys:
            found.append(
                f"stale EXEMPT entry (no hit matches it): {key[0]}: {key[1]!r}"
            )
    for hit in hits:
        if not hit.passes and (hit.path, hit.text) not in exempt:
            found.append(
                f"{hit.path}:{hit.line}: pause {hit.phrase!r} with no {MARKER!r} in its window"
            )
    return found


def test_every_pause_in_a_skill_or_command_ends_with_the_marker_or_is_exempt(capsys):
    hits = scan()
    with capsys.disabled():
        print()  # the sorted hits, so a fix can classify each one
        for hit in hits:
            state = (
                "ok"
                if hit.passes
                else "EXEMPT"
                if (hit.path, hit.text) in EXEMPT
                else "FAIL"
            )
            print(f"{state:6} {hit.path}:{hit.line}: {hit.phrase!r}")
    assert problems(hits, EXEMPT) == []


# --- mutation fixtures: tmp files only, no repo file is touched ---------------------------------


def write_skill(tmp_path: Path, text: str, name: str = "x") -> Path:
    path = tmp_path / "src/superclaude/skills" / name / "SKILL.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


PAUSE = "Wait for the user to approve before you go on."


def test_a_pause_with_the_marker_instruction_in_its_own_block_passes(tmp_path):
    write_skill(
        tmp_path,
        f"# Step\n\n{PAUSE} End the message with one line that starts exactly "
        f"`{MARKER}` and the question.\n",
    )
    hits = scan(tmp_path)
    assert len(hits) == 1 and hits[0].passes
    assert problems(hits, {}) == []


def test_a_marker_sentence_forty_lines_away_does_not_cover_the_pause(tmp_path):
    filler = "\n".join(f"Filler line {n} about something else." for n in range(40))
    write_skill(
        tmp_path,
        f"# Step\n\n{PAUSE}\n\n{filler}\n\nEnd the message with `{MARKER}` and the question.\n",
    )
    hits = scan(tmp_path)
    assert len(hits) == 1 and not hits[0].passes
    assert problems(hits, {}) == [
        f"src/superclaude/skills/x/SKILL.md:3: pause {hits[0].phrase!r} with no {MARKER!r} in its window"
    ]


def test_a_marker_in_the_next_eight_non_blank_lines_covers_the_pause(tmp_path):
    near = "\n".join(f"- point {n}" for n in range(7))
    write_skill(tmp_path, f"{PAUSE}\n\n{near}\n- end with `{MARKER}`\n")
    assert scan(tmp_path)[0].passes
    far = "\n".join(f"- point {n}" for n in range(8))
    write_skill(tmp_path, f"{PAUSE}\n\n{far}\n- end with `{MARKER}`\n", name="y")
    assert [h.passes for h in scan(tmp_path)] == [
        True,
        False,
    ]  # x passes, y is one too far


def test_a_pause_that_uses_ask_user_question_in_its_window_passes(tmp_path):
    write_skill(tmp_path, f"{PAUSE} Use the AskUserQuestion tool with the options.\n")
    hits = scan(tmp_path)
    assert hits[0].passes and problems(hits, {}) == []


def test_an_exempt_entry_with_an_empty_reason_is_an_error(tmp_path):
    write_skill(tmp_path, f"{PAUSE}\n")
    hit = scan(tmp_path)[0]
    key = (hit.path, hit.text)
    assert problems([hit], {key: "a real reason"}) == []
    assert problems([hit], {key: ""}) == [
        f"EXEMPT entry has an empty reason: {key[0]}: {key[1]!r}"
    ]
    assert problems([hit], {key: "   "})[0].startswith(
        "EXEMPT entry has an empty reason"
    )


def test_a_stale_exempt_entry_is_an_error(tmp_path):
    write_skill(tmp_path, f"{PAUSE} End with `{MARKER}`.\n")
    stale = {
        ("src/superclaude/skills/x/SKILL.md", "a line that is gone"): "was a pause"
    }
    assert problems(scan(tmp_path), stale) == [
        "stale EXEMPT entry (no hit matches it): src/superclaude/skills/x/SKILL.md: "
        "'a line that is gone'"
    ]


def test_a_hit_inside_a_fenced_block_with_no_exemption_fails(tmp_path):
    write_skill(tmp_path, f"# Template\n\n```text\n{PAUSE}\n```\n")
    hits = scan(tmp_path)
    assert len(hits) == 1 and not hits[0].passes  # the fence is not skipped
    assert problems(hits, {}) != []
    key = (hits[0].path, hits[0].text)
    assert problems(hits, {key: "template text for a person-facing prompt"}) == []


def test_a_table_row_and_a_list_item_are_blocks_of_their_own(tmp_path):
    write_skill(
        tmp_path,
        f"| step | rule |\n| --- | --- |\n| 1 | {PAUSE} |\n| 2 | end with `{MARKER}` |\n",
    )
    assert scan(tmp_path)[0].passes  # the next rows are inside the 8 non-blank lines
    write_skill(
        tmp_path,
        f"- {PAUSE}\n  continued here, then `{MARKER}` in the same item.\n- next item\n",
        name="y",
    )
    assert all(h.passes for h in scan(tmp_path))


def test_the_scan_reads_skills_and_commands_and_never_the_core_docs(tmp_path):
    for sub in ("skills/a", "commands/sc", "core"):
        folder = tmp_path / "src/superclaude" / sub
        folder.mkdir(parents=True)
        (folder / "doc.md").write_text(f"{PAUSE}\n", encoding="utf-8")
    assert {h.path.split("/")[2] for h in scan(tmp_path)} == {"skills", "commands"}


def test_the_marker_constant_is_the_one_the_sweep_detects():
    assert MARKER == "DECISION NEEDED:"
