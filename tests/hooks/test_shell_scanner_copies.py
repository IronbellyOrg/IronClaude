"""The two copies of the shell command scanner may differ only in the listed places.

`block-bare-python.sh` and `require-orca-worktree-agent.sh` each embed their own copy
of the same awk scanner. Nothing shares the text, so a fix made in one copy can be
forgotten in the other. This test reads both scripts as text (it starts no hook) and
fails when the copies differ anywhere outside `ALLOWED`.

When it fails: either carry the change to the other copy, or, when the difference is
meant, add it to `ALLOWED` with the reason.
"""

import difflib
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[2] / "src/superclaude/hooks/scripts"
PYTHON_HOOK = SCRIPTS / "block-bare-python.sh"
WORKTREE_HOOK = SCRIPTS / "require-orca-worktree-agent.sh"

OPEN_MARKER = "read -r -d '' SCANNER <<'AWK'"
CLOSE_MARKER = "AWK"


def scanner_lines(text: str) -> list[str]:
    """The lines between the opening marker line and the next line that is exactly AWK."""
    lines = text.split("\n")
    opens = [i for i, line in enumerate(lines) if line == OPEN_MARKER]
    assert len(opens) == 1, (
        f"expected exactly one scanner opening line {OPEN_MARKER!r}, found {len(opens)}"
    )
    start = opens[0] + 1
    assert CLOSE_MARKER in lines[start:], (
        f"no closing line {CLOSE_MARKER!r} after the scanner opening line"
    )
    return lines[start : lines.index(CLOSE_MARKER, start)]


def differing_places(
    first: list[str], second: list[str]
) -> list[tuple[tuple[str, ...], tuple[str, ...]]]:
    """Each place where the texts differ, in order: (lines of first, lines of second)."""
    matcher = difflib.SequenceMatcher(None, first, second, autojunk=False)
    return [
        (tuple(first[i1:i2]), tuple(second[j1:j2]))
        for tag, i1, i2, j1, j2 in matcher.get_opcodes()
        if tag != "equal"
    ]


# Each entry: (lines of block-bare-python.sh, lines of require-orca-worktree-agent.sh).
# Why they differ: the python hook reports a command word at once, while the worktree
# hook must collect the words after `orca` and judge them when the command ends.
ALLOWED = [
    # Only the worktree hook collects the words of an orca command (track) and judges
    # them at the end of the command (fin).
    (
        (),
        (
            "    isorca[d] = 0",
            "}",
            "# Per-command collection: once the command word is `orca`, every later word of",
            "# that simple command is recorded (first two non-option words, --agent, --help).",
            "function track(o, w) {",
            '    if (w == "--agent" || w ~ /^--agent=/) hasagent[o] = 1',
            '    else if (w == "--help" || w == "-h") hashelp[o] = 1',
            "    else if (w !~ /^-/) { nargs[o]++; if (nargs[o] == 1) a1[o] = w; else if (nargs[o] == 2) a2[o] = w }",
            "}",
            "function fin(o) {",
            "    if (!isorca[o]) return",
            "    isorca[o] = 0",
            '    if (a1[o] == "worktree" && a2[o] == "create" && !hasagent[o] && !hashelp[o]) { print "orca"; exit }',
        ),
    ),
    # The worktree hook judges the collected words wherever a command ends (fin);
    # the last three entries are the same kind.
    (
        (
            'function sep(o) { endword(o); need[o] = !noc[o]; wrap[o] = ""; parg[o] = 0; skn[o] = 0; tst[o] = 0 }',
        ),
        (
            'function sep(o) { endword(o); fin(o); need[o] = !noc[o]; wrap[o] = ""; parg[o] = 0; skn[o] = 0; tst[o] = 0 }',
        ),
    ),
    # A later word of an orca command is collected instead of ignored.
    (
        ("    if (!need[o]) return",),
        ("    if (!need[o]) { if (isorca[o]) track(o, w); return }",),
    ),
    # The command word each hook looks for.
    (
        (
            '    if (b == "python" || b == "python3" || b == "pip" || b == "pip3") { print b; exit }',
        ),
        (
            '    if (b == "orca" || b ~ /^\\$/ || (b == "orca-ide" && !isorca[o])) { isorca[o] = 1; nargs[o] = 0; a1[o] = ""; a2[o] = ""; hasagent[o] = 0; hashelp[o] = 0 }',
        ),
    ),
    # The three other places where a command ends (fin).
    (
        ('        if (ct[o] == "bt") { endword(o); d--; return }',),
        ('        if (ct[o] == "bt") { endword(o); fin(o); d--; return }',),
    ),
    (
        ("        endword(o)",),
        ("        endword(o); fin(o)",),
    ),
    (
        ("    while (d >= 1) { if (iscmd(ct[d])) endword(d); d-- }",),
        ("    while (d >= 1) { if (iscmd(ct[d])) { endword(d); fin(d) }; d-- }",),
    ),
]


def test_scanner_copies_differ_only_in_the_allowed_places():
    places = differing_places(
        scanner_lines(PYTHON_HOOK.read_text()), scanner_lines(WORKTREE_HOOK.read_text())
    )
    assert places == ALLOWED


def test_a_changed_shared_line_is_reported(tmp_path):
    text = PYTHON_HOOK.read_text()
    shared = scanner_lines(text)[0]
    assert shared in scanner_lines(WORKTREE_HOOK.read_text())
    assert text.count(shared + "\n") == 1
    changed = shared + "  # drift"
    copy = tmp_path / "block-bare-python.sh"
    copy.write_text(text.replace(shared + "\n", changed + "\n"))

    places = differing_places(
        scanner_lines(copy.read_text()), scanner_lines(WORKTREE_HOOK.read_text())
    )

    assert places != ALLOWED
    assert any(changed in first for first, _ in places)


@pytest.mark.parametrize(
    "text",
    [
        "no scanner here\n",
        f"{OPEN_MARKER}\nbody\n",
        f"{OPEN_MARKER}\na\n{CLOSE_MARKER}\n{OPEN_MARKER}\nb\n{CLOSE_MARKER}\n",
    ],
    ids=["no-opening-line", "no-closing-line", "two-opening-lines"],
)
def test_scanner_lines_refuses_a_text_without_one_marked_scanner(text):
    with pytest.raises(AssertionError, match="scanner opening line"):
        scanner_lines(text)
