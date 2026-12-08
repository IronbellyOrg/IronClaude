2dc5a2fa39a769f169eee904c0489aa1ccc4b967
Review one task for spec compliance.

Task brief: ## Task 3: Add the fold test file and prove its checks can fail

Depends on: Task 2

Covers R-008, the survival side of R-005 and the test-file part of R-007.

Create `tests/skills/test_spec_panel_diffgate_fold.py`, parametrized over both command copies the way `tests/skills/test_review_loop_extension.py` does (same `_flat` and `_bullet` helpers, written locally; import nothing from another test module). Its module docstring says these are static text checks and names all five not-written cases of the Constraints with the reason (they exist only for the archived program). Cases, each one test function parametrized over the two copies (the changed-surface case is one function, not one function per phrase):

- Held-count disclosure: bullet 5 holds `` `scoped PASS: changed lines + prior blockers` ``, then `; <N> critical or major finding(s) deferred, demoted or withdrawn`, and `zero is written as 0`.
- Fix map per hunk: bullet 6 holds `fix map`, `the changed hunk it edited`, `declined <id>` and `which changed hunk answers which finding`.
- Changed-surface review: bullet 5 holds `the hunks changed against the baseline`, `plus the prior blocking findings`, `read-only context that cannot widen that surface`, `an unchanged line is reviewed only when a changed hunk breaks it`, `quotes the changed line that depends on it`, `a finding outside the surface is never blocking` and `an empty diff leaves every prior blocking finding open`.
- Fold survival, with pins computed once while writing the test: apply the very helper the test uses on the live files to the base text from `git show "$MB:<path>"` (with `MB` read and guarded). Pin the sha256 of the text of bullets 1, 2, 3, 4 and 7 (identical in both copies: one constant each, checked against both); the sha256 of the hard-gate section of each copy (the heading line through the line before the next `## ` heading, lines joined with a newline; two constants, which differ); the sha256 of the source copy's `## Unattended mode` section by the same definition (the heading `## Unattended mode` at line 453 through line 464, the line before `## Boundaries`, at the base) and of the source copy's line 23, its second usage line, which lists `[--unattended]`; the counts of lines containing `--unattended` (4 in the source copy, 1 in the plugin copy); the `## Unattended mode` heading present in the source copy only, with a comment that the plugin copy lacking it is an existing difference this change does not fix and the test never forces; and exactly seven single-line bullets in order in each copy. A comment names the base commit id.

Prove the checks can fail, in two scratch steps that edit no repository file except through the probe below:

- Pin sensitivity (MF-1): one shell block with `MB` read and guarded, then one scratch `uv run python` call that reads `MB` from its environment and loads `tests/skills/test_spec_panel_diffgate_fold.py` by file path (`importlib.util.spec_from_file_location`), so that it runs the new test's own section helper and its own pin. The test file defines them under fixed names: the module-level function `_unattended_section_sha256(text)` (the sha256 of the section by the definition above) and the constant `UNATTENDED_SECTION_SHA256`. The call makes these assertions in this order: (a) `_unattended_section_sha256(base_text) == UNATTENDED_SECTION_SHA256`, where `base_text` is the output of `git show "$MB:src/superclaude/commands/spec-panel.md"`; (b) the non-blank lines of the section after its heading line (NF-1: the heading line is not deleted and not counted) that hold no `--unattended` are exactly six, at base lines 455, 458, 459, 460, 462 and 463 (the flag is on 457 and 461); (c) for each of those six, delete only that line from `base_text`, assert by content, not by number alone, that the deleted line is the intended one (its text starts with `The shared rules are in`, `- **Report directory.**`, `- **Contract.**`, `- **Person-mode flags.**`, `- **Nested invocations.**` or `- **Outward actions.**` respectively), and assert `_unattended_section_sha256(mutated_text) != UNATTENDED_SECTION_SHA256`. It prints one line per mutation (line number, the first 40 characters of the deleted line, result); a failed assertion fails the step. Save the output to `./artifacts/t3-mutation-check.log`.
- Revert probe, run as one shell block with `MB` read and guarded: `T=$(mktemp -d)`; save the two live command files as `$T/src.md` and `$T/plugin.md` (both are named `spec-panel.md`, so never copy them into one directory under their own names) and record `sha256sum "$T/src.md" "$T/plugin.md" > "$T/saved.sha256"`; overwrite each live command file with `git show "$MB:<its path>" > <its path>`; run the new test file and save the output to `./artifacts/t3-revert-probe.log`; copy `$T/src.md` and `$T/plugin.md` back to their paths; compare `sha256sum` of the two live files with `$T/saved.sha256`; only if both match, run `rm -rf -- "${T:?}"`; if either differs, keep `T`, write its path to the log and fail the task. Do not use the git stash.

Acceptance criteria:
- [T3.AC1] `uv run pytest tests/skills/test_spec_panel_diffgate_fold.py -q` passes for both copies.
- [T3.AC2] `./artifacts/t3-revert-probe.log` shows the held-count, fix map and changed-surface cases failing and the survival cases passing on the base text; `./artifacts/t3-mutation-check.log` shows the assertion `_unattended_section_sha256(base_text) == UNATTENDED_SECTION_SHA256` holding and, for each of the six non-flag lines (455, 458, 459, 460, 462, 463), the content check of the deleted line and the assertion `_unattended_section_sha256(mutated_text) != UNATTENDED_SECTION_SHA256` holding (MF-1); the log ends with `RESTORE VERIFIED` printed only after the checksum comparison succeeded; after the probe `git diff --stat` lists both command files again.
- [T3.AC3] `uv run ruff check tests/skills/test_spec_panel_diffgate_fold.py` and `uv run ruff format --check tests/skills/test_spec_panel_diffgate_fold.py` exit 0.
- [T3.AC4] No existing test file is edited, or, if one of the four pinned-bullet test files fails because of the new wording, only the expectation line it pins is edited and the edit is listed in `./artifacts/t3-revert-probe.log`.
Global constraints: - Files that may change: the two command files above, one new test file `tests/skills/test_spec_panel_diffgate_fold.py`, and expectation lines in existing tests only where one fails because of the new wording (the wording below keeps every phrase those tests pin, so no such edit is expected). The files of this package (its `artifacts/` folder and progress ledger) change as well.
- Edit only Review Loop bullets 5 and 6 in each command copy. Bullets 1 to 4 and 7, the `## Review-loop prompts (hard gate)` section and the `## Unattended mode` section stay byte-identical. No new section, flag, ledger or helper program. Nothing from the Diffgate archive is copied.
- The plugin copy is already out of step with the source copy (it has no `## Unattended mode` section and `--unattended` appears on 1 line there against 4 in the source copy). Record that difference in the test; do not bring the rest of the plugin copy in step.
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` and its `fixmap-v1` block are not edited.
- Five cases exist only for the archived Diffgate program and are not written, in the plan and in the test docstring: stale baseline, duplicated finding id, out-of-order review, edit spanning a section boundary, incorrect fix mapping. A prose fold has nothing to run them against.
- The tests are static text checks of both command copies. They do not claim that a model obeys the prose.
- Never stage anything under `.claude/` (the output of `make sync-dev`). The pull request goes to `IronbellyOrg/IronClaude`, base `integration`. Pull request 1035 is merged and is not touched.
- The base commit is named only as the output of `git merge-base HEAD origin/integration` (today `ca3435a9b`), never by the moving ref alone. Every shell call starts a fresh shell, so no variable survives from one call to the next: each block that needs the base locates the package with `PKG=$(ls -d .dev/tasks/*/TASK-WF-foldDiffgate2-20261202-000932 | head -n 1)`, reads `MB=$(cat "$PKG/artifacts/base-sha.txt")` and stops unless `: "${MB:?}"` and `git cat-file -e "$MB^{commit}"` both succeed.
- Never use the git stash or `git worktree add`. A temporary directory is made with `T=$(mktemp -d)` and removed only with `rm -rf -- "${T:?}"`, and only after the thing it protects has been verified.
- A check that fails also on the base commit is reported as pre-existing, not marked invalid. A failure only on this branch is fixed inside the allowed files or written to `.dev/issues/877/blocker.md`.
Start sha: 2dc5a2fa39a769f169eee904c0489aa1ccc4b967
Diff against the start snapshot: 
--- new file since the start snapshot: tests/skills/test_spec_panel_diffgate_fold.py ---
"""Pins for the Diffgate fold into the Review Loop of ``/sc:spec-panel`` (issue 877).

The fold is prose only: Review Loop bullets 5 and 6 of both command copies state
three contracts that the earlier text stated only partly (a disclosed count of
held-back critical or major findings, a fix map that names the changed hunk per
finding, and a re-review surface limited to the changed hunks plus the prior
blocking findings). Nothing from the archived Diffgate program is copied.

These are static text checks of both command copies. They do not claim that a
model obeys the prose.

Five behaviours exist only for the archived Diffgate program and are NOT written
here, because a prose fold has nothing to run them against: stale baseline,
duplicated finding id, out-of-order review, edit spanning a section boundary,
incorrect fix mapping.

Survival pins (bullets 1 to 4 and 7, the hard-gate section, the source copy's
``## Unattended mode`` section and its second usage line) were computed once from
the base commit ca3435a9bd91feccad28811a70d9d692baa1887e with the helpers below.
The plugin copy has no ``## Unattended mode`` section: that is an existing
difference this change does not fix, and no check here forces one.

Enforcement type: STATIC - assertions over the text of both spec-panel copies.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]
SRC = "src/superclaude/commands/spec-panel.md"
PLUGIN = "plugins/superclaude/commands/spec-panel.md"
SPEC_PANELS = (SRC, PLUGIN)
spec_panel = pytest.mark.parametrize("rel", SPEC_PANELS)

# Pins computed from base commit ca3435a9bd91feccad28811a70d9d692baa1887e.
BULLET_SHA256 = {
    1: "4a66059635030714e1f6ce5b86c42f3d5f9462b90624537a7a37905eaeb67159",
    2: "d1fc3576904b647bfad0d672e3b4669a94abae498faf9082d8e9398ee89dfb05",
    3: "dceca1dd36a5500849f6a09c22ec0439b3119835c11142571d18facc46badb88",
    4: "150c1a7ed6108eddd47e634257b3435ce38a367f8ca166462cbe0ba2e4621ffd",
    7: "0bb0fc7ffce434c4cf1d7bd16d5afe03b2e32ec09028da6aa87123de3a7e0e23",
}
HARD_GATE_SHA256 = {
    SRC: "6f14a8f760d826728cc34a2c71d32a2de789bab6606fee25f4a6b0774f654cef",
    PLUGIN: "0c9d2c9b5a901c9e41dad1744e387516efce0f167d6f62c1f7a84955ce1d7b07",
}
UNATTENDED_SECTION_SHA256 = (
    "a7138ef0106e5cf4a7815fd280a578a261aac7c06943b8c6106b0eee9f09ffc4"
)
USAGE_LINE_23_SHA256 = (
    "abaca05e25997f967fc447a3b47ba2d0bc2515bab3d323799c9d0b37cc1a4b31"
)
UNATTENDED_FLAG_LINES = {SRC: 4, PLUGIN: 1}


def _flat(text: str) -> str:
    return " ".join(text.split())


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _text(rel: str) -> str:
    return (_REPO / rel).read_text(encoding="utf-8")


def _bullet_of(text: str, number: int) -> str:
    lines = text.splitlines()
    start = lines.index("## Review Loop") + 1
    return _flat(
        next(line for line in lines[start:] if line.startswith(f"{number}. **"))
    )


def _bullet(rel: str, number: int) -> str:
    return _bullet_of(_text(rel), number)


def _section(text: str, heading: str) -> str:
    """Heading line through the line before the next ``## `` heading, joined by newlines."""
    lines = text.splitlines()
    start = lines.index(heading)
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
        len(lines),
    )
    return "\n".join(lines[start:end])


def _unattended_section_sha256(text: str) -> str:
    return _sha256(_section(text, "## Unattended mode"))


@spec_panel
def test_held_count_disclosure(rel):
    bullet = _bullet(rel, 5)
    line = "`scoped PASS: changed lines + prior blockers`"
    extension = "; <N> critical or major finding(s) deferred, demoted or withdrawn"
    assert line in bullet
    assert extension in bullet
    assert bullet.index(line) < bullet.index(extension)
    assert "zero is written as 0" in bullet


@spec_panel
def test_fix_map_names_the_changed_hunk(rel):
    bullet = _bullet(rel, 6)
    for phrase in (
        "fix map",
        "the changed hunk it edited",
        "declined <id>",
        "which changed hunk answers which finding",
    ):
        assert phrase in bullet, phrase


@spec_panel
def test_changed_surface_review(rel):
    bullet = _bullet(rel, 5)
    for phrase in (
        "the hunks changed against the baseline",
        "plus the prior blocking findings",
        "read-only context that cannot widen that surface",
        "an unchanged line is reviewed only when a changed hunk breaks it",
        "quotes the changed line that depends on it",
        "a finding outside the surface is never blocking",
        "an empty diff leaves every prior blocking finding open",
    ):
        assert phrase in bullet, phrase


@spec_panel
def test_survival_of_the_untouched_bullets(rel):
    for number, pin in BULLET_SHA256.items():
        assert _sha256(_bullet(rel, number)) == pin, f"bullet {number} changed"


@spec_panel
def test_survival_of_the_hard_gate_section(rel):
    section = _section(_text(rel), "## Review-loop prompts (hard gate)")
    assert _sha256(section) == HARD_GATE_SHA256[rel]


@spec_panel
def test_unattended_flag_lines_survive(rel):
    lines = _text(rel).splitlines()
    assert sum("--unattended" in line for line in lines) == UNATTENDED_FLAG_LINES[rel]


def test_unattended_section_survives_in_the_source_copy():
    text = _text(SRC)
    assert _unattended_section_sha256(text) == UNATTENDED_SECTION_SHA256
    assert _sha256(text.splitlines()[22]) == USAGE_LINE_23_SHA256
    assert "[--unattended]" in text.splitlines()[22]


def test_unattended_section_presence_is_unchanged():
    # The plugin copy lacking the section is an existing difference; never forced.
    assert "## Unattended mode" in _text(SRC).splitlines()
    assert "## Unattended mode" not in _text(PLUGIN).splitlines()


@spec_panel
def test_seven_single_line_bullets_in_order(rel):
    lines = _text(rel).splitlines()
    start = lines.index("## Review Loop") + 1
    end = next(i for i in range(start, len(lines)) if lines[i].startswith("## "))
    body = [line for line in lines[start:end] if line.strip()]
    assert len(body) == 7
    for number, line in enumerate(body, start=1):
        assert line.startswith(f"{number}. **")

--- end of tests/skills/test_spec_panel_diffgate_fold.py ---
--- new file since the start snapshot: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t3-mutation-check.log ---
MB=ca3435a9bd91feccad28811a70d9d692baa1887e
(a) helper(base_text) == UNATTENDED_SECTION_SHA256: holds
(b) non-blank, non-flag lines after the heading '## Unattended mode' (line 453): [455, 458, 459, 460, 462, 463]
(c) line 455: 'The shared rules are in `~/.claude/WORKE' deleted -> helper(mutated) != pin: True
(c) line 458: '- **Report directory.** `--report-dir <d' deleted -> helper(mutated) != pin: True
(c) line 459: '- **Contract.** `<report-dir>/return-con' deleted -> helper(mutated) != pin: True
(c) line 460: '- **Person-mode flags.** None is refused' deleted -> helper(mutated) != pin: True
(c) line 462: '- **Nested invocations.** None.' deleted -> helper(mutated) != pin: True
(c) line 463: '- **Outward actions.** It pushes, commit' deleted -> helper(mutated) != pin: True
MUTATION CHECK OK

--- end of .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t3-mutation-check.log ---
--- new file since the start snapshot: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t3-revert-probe.log ---
MB=ca3435a9bd91feccad28811a70d9d692baa1887e
saved copies in /tmp/tmp.qRaioVyXq9 (removed only after the restore is verified)
== new test file run on the BASE text of both command files

tests/skills/test_spec_panel_diffgate_fold.py FFFFFF..........           [100%]

=================================== FAILURES ===================================
______ test_held_count_disclosure[src/superclaude/commands/spec-panel.md] ______
tests/skills/test_spec_panel_diffgate_fold.py:105: in test_held_count_disclosure
    assert extension in bullet
E   AssertionError: assert '; <N> critical or major finding(s) deferred, demoted or withdrawn' in '5. **Re-review output**: first a table of prior blocking findings `resolved|open|regressed` (`regressed` = a finding ...se `~/.claude/agents/rf-qa.md`; the rules in this section apply on top of it and stand alone when that file is unread.'
____ test_held_count_disclosure[plugins/superclaude/commands/spec-panel.md] ____
tests/skills/test_spec_panel_diffgate_fold.py:105: in test_held_count_disclosure
    assert extension in bullet
E   AssertionError: assert '; <N> critical or major finding(s) deferred, demoted or withdrawn' in '5. **Re-review output**: first a table of prior blocking findings `resolved|open|regressed` (`regressed` = a finding ...se `~/.claude/agents/rf-qa.md`; the rules in this section apply on top of it and stand alone when that file is unread.'
_ test_fix_map_names_the_changed_hunk[src/superclaude/commands/spec-panel.md] __
tests/skills/test_spec_panel_diffgate_fold.py:119: in test_fix_map_names_the_changed_hunk
    assert phrase in bullet, phrase
E   AssertionError: fix map
E   assert 'fix map' in '6. **Reviser contract**: the report carries a `Reviser brief` just above the final `verdict:` line, listing only bloc...ng or narrowing to adding and reports the byte size before and after, with the bytes added and deleted per finding id.'
_ test_fix_map_names_the_changed_hunk[plugins/superclaude/commands/spec-panel.md] _
tests/skills/test_spec_panel_diffgate_fold.py:119: in test_fix_map_names_the_changed_hunk
    assert phrase in bullet, phrase
E   AssertionError: fix map
E   assert 'fix map' in '6. **Reviser contract**: the report carries a `Reviser brief` just above the final `verdict:` line, listing only bloc...ng or narrowing to adding and reports the byte size before and after, with the bytes added and deleted per finding id.'
_____ test_changed_surface_review[src/superclaude/commands/spec-panel.md] ______
tests/skills/test_spec_panel_diffgate_fold.py:134: in test_changed_surface_review
    assert phrase in bullet, phrase
E   AssertionError: the hunks changed against the baseline
E   assert 'the hunks changed against the baseline' in '5. **Re-review output**: first a table of prior blocking findings `resolved|open|regressed` (`regressed` = a finding ...se `~/.claude/agents/rf-qa.md`; the rules in this section apply on top of it and stand alone when that file is unread.'
___ test_changed_surface_review[plugins/superclaude/commands/spec-panel.md] ____
tests/skills/test_spec_panel_diffgate_fold.py:134: in test_changed_surface_review
    assert phrase in bullet, phrase
E   AssertionError: the hunks changed against the baseline
E   assert 'the hunks changed against the baseline' in '5. **Re-review output**: first a table of prior blocking findings `resolved|open|regressed` (`regressed` = a finding ...se `~/.claude/agents/rf-qa.md`; the rules in this section apply on top of it and stand alone when that file is unread.'
=========================== short test summary info ============================
FAILED tests/skills/test_spec_panel_diffgate_fold.py::test_held_count_disclosure[src/superclaude/commands/spec-panel.md]
FAILED tests/skills/test_spec_panel_diffgate_fold.py::test_held_count_disclosure[plugins/superclaude/commands/spec-panel.md]
FAILED tests/skills/test_spec_panel_diffgate_fold.py::test_fix_map_names_the_changed_hunk[src/superclaude/commands/spec-panel.md]
FAILED tests/skills/test_spec_panel_diffgate_fold.py::test_fix_map_names_the_changed_hunk[plugins/superclaude/commands/spec-panel.md]
FAILED tests/skills/test_spec_panel_diffgate_fold.py::test_changed_surface_review[src/superclaude/commands/spec-panel.md]
FAILED tests/skills/test_spec_panel_diffgate_fold.py::test_changed_surface_review[plugins/superclaude/commands/spec-panel.md]
========================= 6 failed, 10 passed in 0.13s =========================
pytest-exit=1
checksums of both live files match the saved copies
RESTORE VERIFIED

--- end of .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t3-revert-probe.log ---
--- new file since the start snapshot: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t3-checks.log ---
== pytest new file after the restore

tests/skills/test_spec_panel_diffgate_fold.py ................           [100%]

============================== 16 passed in 0.07s ==============================
== ruff check
All checks passed!
ruff-check-exit=0
== ruff format --check
1 file already formatted
ruff-format-exit=0
== git status of tests (only the new file may appear)
?? tests/skills/test_spec_panel_diffgate_fold.py
== git diff --stat
 plugins/superclaude/commands/spec-panel.md | 4 ++--
 src/superclaude/commands/spec-panel.md     | 4 ++--
 2 files changed, 4 insertions(+), 4 deletions(-)

--- end of .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t3-checks.log ---
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
