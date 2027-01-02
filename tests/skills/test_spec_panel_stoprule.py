"""Static checks for /sc:spec-panel-stoprule, its protocol skill and the finding-grader agent.

Enforcement type: STATIC (these tests prove the text exists, not that a reviewer obeys it;
only tests/skills/test_stoprule_script.py proves behaviour). The variant is built from the
472-line Arm B base (owner ruling), pinned here as a byte-identical fixture.
"""

import hashlib
import re
from pathlib import Path

import pytest

from superclaude.cli import install_skills
from tests.skills.test_review_severity_rule import AT_CAP_CLAUSES, CANONICAL_CAP_TEXT

_REPO = Path(__file__).resolve().parents[2]
_SRC = _REPO / "src/superclaude"
VARIANT = _SRC / "commands/spec-panel-stoprule.md"
SKILL_DIR = _SRC / "skills/sc-spec-panel-stoprule-protocol"
SKILL = SKILL_DIR / "SKILL.md"
RUBRIC = SKILL_DIR / "refs/rubric.md"
AGENT = _SRC / "agents/finding-grader.md"
BASE = Path(__file__).resolve().parent / "fixtures/stoprule/spec-panel-armb-base.md"
BASE_SHA256 = "c8d80346a96cb528fce6cff3bcadfed5bc95d1eee48dea0ac275404314b8df2f"
RUBRIC_SHA12 = "dbc4926c7421"  # .dev/tasks/to-do/TASK-WF-spec-20261108-181616/artifacts/t1-rubric-sha256.txt
RULE = "generates a finding; it is blocking only under rubric B1-B3 of the Review Loop, otherwise minor."


def text(path):
    return path.read_text(encoding="utf-8")


def review_loop_bullets(body):
    section = body[body.index("## Review Loop\n") :].split("\n## ", 1)[0]
    return [ln for ln in section.splitlines() if re.match(r"^\d+\. \*\*", ln)]


# Planned edits are allowed only at these base line numbers (1-based, in the pinned base
# fixture); the same text anywhere else is drift. Every other base line must appear at its
# shifted position in the variant, byte for byte.
# Issue 734: the variant gains an unattended mode. Three insertions, all keyed by base line number:
# the Activation sentence below, a third Usage line after SECOND_USAGE, and UNATTENDED_BLOCK
# directly before the base line `## Boundaries`. Every line of the block is pinned exactly.
ACTIVATION_UNATTENDED = (
    "Under `--unattended` this command runs as a worker and applies the "
    "`## Unattended mode` section below; its base is the 472-line Arm B `spec-panel.md`."
)
OLD_ACTIVATION = (
    "This variant deliberately has no `## Unattended mode` section and does not accept "
    "`--unattended`; its base is the 472-line Arm B `spec-panel.md`."
)
THIRD_USAGE = (
    "/sc:spec-panel-stoprule @<file> --mode critique --unattended --report-dir <dir> "
    "[--re-review <prior-report> --baseline <saved-copy>] [--focus area1,area2,...] "
    '[--experts "name1,name2"]'
)
BOUNDARIES_BASE_LINE = (
    449  # the base line `## Boundaries`; the block goes directly before it
)
UNATTENDED_BLOCK = (
    "## Unattended mode",
    "",
    "The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This section lists only what `/sc:spec-panel-stoprule` resolves itself.",
    "",
    "- **Switch.** It applies only when `--unattended` is a standalone argument token outside any quoted argument; otherwise nothing here applies and no worker contract is written.",
    "- **Report directory.** `--report-dir <dir>` only, with the WC-4 refusal printed in chat only when it is missing; a directory inside `.git/` or `.codegraph/`, one under the distributable skill, agent or command folders of a `.claude/` folder, one that cannot be created or written, and one that already holds a `return-contract.yaml` or a review report, counts as no usable report directory; the attended `--output <file>` is refused under `--unattended`.",
    "- **Input and flags.** The specification is one readable `@file` (inline content is refused); `--mode critique` is required and `--mode socratic`, `--mode discussion` or a missing `--mode` is refused before any work with a `failed` contract naming the flag in `reason`; `--improve` is refused; `--re-review <prior report>` and `--baseline <saved copy>` pass through, both or neither; one without the other is refused before any work with a `failed` contract naming the missing flag in `reason`.",
    "- **Contract.** `<report-dir>/return-contract.yaml` on every outcome with the WC-4 worker fields; `report_path` is `<report-dir>/spec-panel-stoprule-report.md` when a review report was written and `null` when none was (a refusal before any work, `begin` exit 4 or 5); `artifacts` lists the specification snapshot, the reply files, the revised copy with its disposition file and the WC-15 handoff files, and paths git ignores are left out (WC-4); a `stoprule:` mapping carries `verdict`, `reason`, `review`, `cap`, `confirmed`, `unconfirmed`, `open_ids`, `spec12`, `check_exit` and `revised_copy`, read from the report's last sentinel line and from `stoprule.py` output and never typed from memory.",
    "- **Status.** Checked first, exit 5, `check` exit 6, reason `incomplete`, `unconfirmed` above 0 or an uncovered hunk is `failed`; then PASS with `check` exit 0 is `succeeded`; FAIL at review 1, 2 or 3 is `blocked` with finding ids and counts (never finding text) in `blocked_question`; FAIL at review 4 is `blocked` naming `## Escalation to the user`; `begin` exit 4 is `blocked` and never starts a review; the full table is in the protocol skill.",
    "- **Gates.** None; no question is asked, and Behavioral Flow steps 6 to 6d do not run.",
    "- **Independence.** The review worker is a Task of its own, never the Task that wrote the plan and never the Task that builds it; the Reviser edits only a copy under `<report-dir>/revised/`; the input plan bytes are never changed; the blind graders never see who wrote the plan.",
    "- **Nested invocations.** None; the protocol skill is this command's own activation, and the graders, the auditor and the Reviser are Agent-tool subagents, not `/sc:` commands.",
    "- **Outward actions.** It stages, commits and pushes nothing; it writes only inside the report directory.",
    "",
)

RENAMED = {10, 22, 408, 411, 414, 417, 420}  # title, Usage, Examples
AFTER_TITLE = 10
INSERTED_AFTER_TITLE = (
    "",
    "## Activation",  # owner ruling 2026-11-08: lint-architecture Check 6 needs the heading
    "",
    "> Skill sc:spec-panel-stoprule-protocol",
    "",
    ("startswith", "If the skill is missing at both "),
    "",
    ACTIVATION_UNATTENDED,
)
BULLETS_2_TO_6 = dict(
    zip(
        range(257, 262),
        ["Grading", "Verdict", "Cap", "Re-review output", "Reviser contract"],
    )
)
# Issue 1037: the release-spec template is read from its installed location.
TEMPLATE_READ_LINE = 218
TEMPLATE_READ_OLD = "`src/superclaude/examples/release-spec-template.md`"
TEMPLATE_READ_NEW = (
    "`~/.claude/templates/documents/release-spec-template.md`, else "
    "`.claude/templates/documents/release-spec-template.md`"
)
TEMPLATE_UNREADABLE = "; if neither can be read, say so and name both paths"
MODE_BULLET = 256  # the cap rose to 4 reviews (issue 733): its `review: N of 3` header reads `of 4`
PRECEDENCE = 262
FR8, FR9 = 326, 327
# Edits adopted from today's /sc:spec-panel in the promotion (hunks 1, 2, 3, 5, 6 FR-10 and 7 of the
# stoprule record), again keyed by base line number: the same text anywhere else is drift.
MCP_LINE = 6  # hunk 1: today's mcp-servers
USAGE_AFTER = 22  # hunk 2: the restored second usage line follows the first one
TDD_LINE = 35  # hunk 3: today's --target-release sentence follows step 6a
ROADMAP_WORDING = {
    36,
    38,
}  # hunk 3: steps 6b and 6d say "roadmap generation", not sc:roadmap
TEMPLATE_LINE = 311  # hunk 5: today's table-template wording
FR10 = 328  # hunk 6: today's FR-10 clause (every input class gets a row or a one-line reason)
ROADMAP_ROWS = {399, 400}  # hunk 7: the two sc:roadmap integration rows are removed
TARGET_RELEASE_SENTENCE = (
    "    When `--target-release <release>` is passed (in any run), that value is used as "
    "the target release and the question above is not asked."
)
SECOND_USAGE = (
    "/sc:spec-panel-stoprule [specification_content|@file] [--target-release <release>] "
    "[--output <file>] [--improve]"
)
TEMPLATE_TODAY = (
    "**Template** (7 columns, one row per input class that applies to the guard; the six "
    "classes below are the menu, not a quota, so leave out a class that cannot occur for the "
    "guard and say why in one line):"
)


def expected_lines(base_text):
    """The variant as the planned edits make it: exact strings or (shape, prefix) checks."""
    base = base_text.split("\n")
    out = []
    for n, line in enumerate(base, start=1):
        if n == BOUNDARIES_BASE_LINE:
            assert line == "## Boundaries", f"base line {n} is not `## Boundaries`"
            out.extend(UNATTENDED_BLOCK)
        if n == 2:
            out.append("name: spec-panel-stoprule")
        elif n == 3:
            out.append(
                line[:-1] + ' (experimental variant: computed review-loop verdict)"'
            )
        elif n in RENAMED:
            renamed = line.replace("/sc:spec-panel ", "/sc:spec-panel-stoprule ", 1)
            assert renamed != line, f"base line {n} holds no /sc:spec-panel to rename"
            out.append(renamed)
        elif n == TEMPLATE_READ_LINE:
            assert TEMPLATE_READ_OLD in line, (
                f"base line {n} is not the template read line"
            )
            out.append(
                line.replace(TEMPLATE_READ_OLD, TEMPLATE_READ_NEW) + TEMPLATE_UNREADABLE
            )
        elif n == MODE_BULLET:
            adopted = line.replace("`review: N of 3` header", "`review: N of 4` header")
            assert adopted != line, f"base line {n} holds no `review: N of 3` header"
            out.append(adopted)
        elif n in BULLETS_2_TO_6:
            out.append(("startswith", f"{n - 255}. **{BULLETS_2_TO_6[n]}**"))
        elif n == PRECEDENCE:
            out.append(
                line.removesuffix(".") + ", and may not change the rubric or its hash."
            )
        elif n == FR8:
            out.append(
                line.replace(
                    "automatically generates a finding with **MAJOR** severity minimum.",
                    RULE,
                )
            )
        elif n == FR9:
            out.append(
                line.replace("is classified as **MAJOR** severity minimum.", RULE)
            )
        elif n == MCP_LINE:
            out.append(line.replace("[context7]", "[litellm, context7]"))
        elif n in ROADMAP_WORDING:
            adopted = line.replace(
                "output intended for sc:roadmap)",
                "output intended for roadmap generation)",
            ).replace(
                "feed the output into sc:roadmap (",
                "feed the output into roadmap generation (",
            )
            assert adopted != line, (
                f"base line {n} holds no sc:roadmap wording to adopt"
            )
            out.append(adopted)
        elif n == TEMPLATE_LINE:
            out.append(TEMPLATE_TODAY)
        elif n == FR10:
            adopted = line.replace(
                "all guards enumerated)",
                "all guards enumerated, and every input class either given a row or left out "
                "with its one-line reason)",
            )
            assert adopted != line, f"base line {n} holds no FR-10 clause to adopt"
            out.append(adopted)
        elif n in ROADMAP_ROWS:
            continue
        else:
            out.append(line)
        if n == USAGE_AFTER:
            out.append(SECOND_USAGE)
            out.append(THIRD_USAGE)
        if n == TDD_LINE:
            out.append(TARGET_RELEASE_SENTENCE)
        if n == AFTER_TITLE:
            out.extend(INSERTED_AFTER_TITLE)
        if n == PRECEDENCE:
            out.append(("startswith", "8. **Procedure** (critique mode only): "))
    return out


def drift(variant_text, base_text):
    """(variant line no, expected, actual) for every position that breaks its rule.

    Planned edits are allowed only at the base line numbers above; the same text anywhere
    else is drift, and so is any added, removed or changed line (blank lines and the final
    newline included).
    """
    want, got = expected_lines(base_text), variant_text.split("\n")
    out = (
        []
        if len(want) == len(got)
        else [(None, f"{len(want)} lines", f"{len(got)} lines")]
    )
    for n, (rule, line) in enumerate(zip(want, got), start=1):
        ok = line.startswith(rule[1]) if isinstance(rule, tuple) else line == rule
        if not ok:
            out.append((n, rule, line))
    return out


def test_base_fixture_is_the_472_line_arm_b_file():
    data = BASE.read_bytes()
    assert hashlib.sha256(data).hexdigest() == BASE_SHA256
    assert len(data.decode("utf-8").splitlines()) == 472
    assert not re.search(r"^## Unattended mode", data.decode("utf-8"), re.M)


def test_variant_frontmatter_title_and_activation():
    body = text(VARIANT)
    assert "\nname: spec-panel-stoprule\n" in body
    assert re.search(
        r'^description: ".*\(experimental variant: computed review-loop verdict\)"$',
        body,
        re.M,
    )
    assert "\n# /sc:spec-panel-stoprule - " in body
    assert "\n> Skill sc:spec-panel-stoprule-protocol\n" in body
    assert "E-SKILL-MISSING" in body
    assert (
        "`~/.claude/skills/sc-spec-panel-stoprule-protocol/` and `.claude/skills/sc-spec-panel-stoprule-protocol/`"
        in body
    )


def test_review_loop_has_bullets_1_to_8_in_order():
    bullets = review_loop_bullets(text(VARIANT))
    assert [int(b.split(".", 1)[0]) for b in bullets] == list(range(1, 9))
    names = [re.match(r"^\d+\. \*\*([^*]+)\*\*", b).group(1) for b in bullets]
    assert names == [
        "Mode",
        "Grading",
        "Verdict",
        "Cap",
        "Re-review output",
        "Reviser contract",
        "Precedence",
        "Procedure",
    ]


def test_variant_holds_the_cap_text_and_the_computed_verdict_names():
    body = text(VARIANT)
    assert CANONICAL_CAP_TEXT in body and AT_CAP_CLAUSES[1] in body
    for token in (
        "stoprule.py",
        "sc-spec-panel-stoprule-protocol",
        "verdict: PASS",
        "verdict: FAIL",
    ):
        assert token in body, token


def test_new_wording_is_present():
    body = text(VARIANT)
    bullets = review_loop_bullets(body)
    assert "frozen rubric" in bullets[1] and "not an automatic MAJOR" in bullets[1]
    assert bullets[6].endswith(", and may not change the rubric or its hash.")
    assert "begin` exits 4" in bullets[3] and "## Escalation to the user" in bullets[3]
    assert "late-found" in bullets[4]
    assert (
        "D1..Dk" in bullets[5]
        and "No confirmed blocking findings: make no spec edit" in bullets[5]
    )
    for rule in ("1. **FR-8: GAP Status Rule**", "2. **FR-9: Blank Behavior Rule**"):
        line = next(ln for ln in body.splitlines() if ln.startswith(rule))
        assert line.endswith(RULE) and "**MAJOR** severity minimum" not in line


def test_variant_has_one_unattended_mode_section():
    body = text(VARIANT)
    lines = body.splitlines()
    headings = [
        n for n, ln in enumerate(lines) if re.match(r"^## Unattended mode\s*$", ln)
    ]
    assert len(headings) == 1
    assert headings[0] < lines.index("## Boundaries")
    allowed = {ACTIVATION_UNATTENDED, THIRD_USAGE, *UNATTENDED_BLOCK}
    stray = [ln for ln in lines if "--unattended" in ln and ln not in allowed]
    assert stray == []
    assert OLD_ACTIVATION not in body


def test_variant_equals_the_base_outside_the_replaced_blocks():
    assert drift(text(VARIANT), text(BASE)) == []


def test_the_pre_edit_command_text_drifts():
    """Rebuild the command as it was before issue 734 (the old Activation sentence, no third
    Usage line, no section): the drift check must report it."""
    block = "\n".join(UNATTENDED_BLOCK) + "\n"
    body = text(VARIANT)
    assert (
        ACTIVATION_UNATTENDED in body and THIRD_USAGE + "\n" in body and block in body
    )
    pre_edit = (
        body.replace(ACTIVATION_UNATTENDED, OLD_ACTIVATION, 1)
        .replace(THIRD_USAGE + "\n", "", 1)
        .replace(block, "", 1)
    )
    assert OLD_ACTIVATION in pre_edit and "## Unattended mode" not in pre_edit.replace(
        OLD_ACTIVATION, ""
    )
    assert drift(pre_edit, text(BASE)) != []


ANCHOR = "## Integration Patterns\n"


@pytest.mark.parametrize(
    "case",
    [
        (
            "## Behavioral Flow",
            "## Behavioural Flow",
        ),  # (a) one character of an inherited line
        (
            "--focus requirements,architecture\n",
            "--focus requirements\n",
        ),  # (b) an Examples argument
        ("[--iterations N]", "[--iteration N]"),  # (c) a Usage flag
        (
            "/sc:spec-panel @final_spec.yml",
            "/sc:spec-panel-stoprule @final_spec.yml",
        ),  # (d) rename outside Examples
        (
            ANCHOR,
            ANCHOR + "\n> Skill sc:spec-panel-stoprule-protocol\n",
        ),  # (e) activation line elsewhere
        ("bullet8", None),  # (f) the bullet-8 line copied elsewhere
        ("skill-missing", None),  # (g) the skill-missing line copied elsewhere
        (
            "> Skill sc:spec-panel-stoprule-protocol\n",
            "> Skill sc:spec-panel-stoprule-protocol\n> Skill sc:spec-panel-stoprule-protocol\n",
        ),  # (h) duplicated in place
        (ANCHOR, ANCHOR + "\n"),  # (i) an added blank line
        (
            "(experimental variant: computed review-loop verdict)",
            "(experimental variant)",
        ),  # (j) frontmatter wording
        (
            "It applies only when `--unattended` is a standalone",
            "It applies only if `--unattended` is a standalone",
        ),  # (k) a changed word inside the Unattended mode section
        ("section-duplicated", None),  # (l) the section copied once more
        ("section-moved", None),  # (m) the section moved after `## Boundaries`
        (THIRD_USAGE + "\n", ""),  # (n) the third Usage line removed
    ],
)
def test_drift_check_catches_a_changed_inherited_line(tmp_path, case):
    body = text(VARIANT)
    old, new = case
    block = "\n".join(UNATTENDED_BLOCK) + "\n"
    if old == "section-duplicated":
        old, new = block, block + block
    elif old == "section-moved":
        old = new = ANCHOR  # identity replace: the move is made on `body` itself
        body = body.replace(block, "", 1) + "\n" + block
    elif old == "bullet8":
        old, new = ANCHOR, ANCHOR + "\n" + review_loop_bullets(body)[7] + "\n"
    elif old == "skill-missing":
        line = next(
            ln
            for ln in body.splitlines()
            if ln.startswith("If the skill is missing at both ")
        )
        old, new = ANCHOR, ANCHOR + "\n" + line + "\n"
    assert body.count(old) >= 1, old
    copy = tmp_path / "variant.md"
    copy.write_text(body.replace(old, new, 1), encoding="utf-8")
    assert drift(text(copy), text(BASE)) != []


def test_drift_check_catches_a_lost_final_newline(tmp_path):
    copy = tmp_path / "variant.md"
    copy.write_text(text(VARIANT).rstrip("\n"), encoding="utf-8")
    assert drift(text(copy), text(BASE)) != []


def test_no_new_src_superclaude_paths():
    for path in (SKILL, RUBRIC, AGENT):
        assert "src/superclaude" not in text(path), path
    # One fewer than the base: the template read line no longer names the source tree.
    assert (
        text(VARIANT).count("src/superclaude")
        == text(BASE).count("src/superclaude") - 1
    )


def test_skill_uses_the_uv_no_project_form_and_installs_standalone():
    body = text(SKILL)
    assert 'uv run --no-project python "<skill base>/scripts/stoprule.py"' in body
    assert "python -m" not in body
    assert (
        install_skills._has_corresponding_command("sc-spec-panel-stoprule-protocol")
        is False
    )


def test_rubric_hash_is_pinned():
    assert hashlib.sha256(RUBRIC.read_bytes()).hexdigest()[:12] == RUBRIC_SHA12


# Issue 1944: what the script does with a long grader reason, and when a grader model is recorded.
ROW_PHRASES = {
    "| S5 apply-grades |": (
        "a reason of more than 25 words does not reject the reply",
        "stores its first 25 words and marks the grade record `why_cut`",
    ),
    "| S9 finalize |": (
        "read the served model id from each grader call's own result or transcript",
        "every grader call of the review shows the same served model id",
        "a requested model, an alias or a setting is never passed",
        "otherwise the option is left out and the record says `unknown`",
        "It never names a model that was not checked",
    ),
}


def check_row_phrases(body):
    for row, phrases in ROW_PHRASES.items():
        (line,) = [ln for ln in body.splitlines() if ln.startswith(row)]
        for phrase in phrases:
            assert phrase in line, f"row {row} lacks {phrase!r}"
    assert "--grader-model sonnet" not in body


def test_skill_rows_state_the_cut_reason_and_the_unknown_grader_model():
    check_row_phrases(text(SKILL))


@pytest.mark.parametrize(
    "phrase", [p for phrases in ROW_PHRASES.values() for p in phrases]
)
def test_row_phrase_check_fails_when_a_phrase_is_dropped(phrase):
    with pytest.raises(AssertionError):
        check_row_phrases(text(SKILL).replace(phrase, ""))


def test_row_phrase_check_fails_when_the_sonnet_example_returns():
    with pytest.raises(AssertionError):
        check_row_phrases(text(SKILL) + "\nfinalize --grader-model sonnet\n")


@pytest.mark.parametrize("path", [VARIANT, SKILL, AGENT])
def test_files_exist(path):
    assert path.is_file()


@pytest.mark.parametrize("name", ["spec-panel-stoprule.md", "spec-panel.md"])
def test_both_commands_read_the_release_spec_template_from_its_installed_location(name):
    """Issue 1037: no repository source layout is needed to find the template."""
    body = text(_SRC / "commands" / name)
    line = next(
        x for x in body.splitlines() if x.startswith("- **Read**: Specification")
    )
    installed = "~/.claude/templates/documents/release-spec-template.md"
    fallback = "`.claude/templates/documents/release-spec-template.md`"
    assert installed in line and fallback in line, line
    assert line.index(installed) < line.index(fallback)
    assert "if neither can be read, say so and name both paths" in line
    assert "src/superclaude/examples/" not in body
    assert (_SRC / "templates/documents/release-spec-template.md").is_file()
