"""Static checks for the merge-guard protocol text (issue #375).

Covers ``refs/merge-guard.md`` (and, from the SKILL.md wiring task on, the lines that
load it): its sections, the single place a cycle id is minted, the fenced-command
rules shared with the other refs, and drift guards that tie the names used in the
text to the pure module ``superclaude.pr_submit.merge_guard``.
"""

from __future__ import annotations

import inspect
import re
from pathlib import Path

import pytest

from superclaude.pr_submit import merge_guard as mg
from tests.pr_submit.test_static_grep import _GH_CMD, _command_lines, _repo_scoped

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-pr-submit-protocol"
REF = SKILL_DIR / "refs" / "merge-guard.md"
ALLOWED_PROGRAMS = frozenset({"git", "gh", "uv", "make", "jq"})
# The removed per-cycle release; spelled in two parts so that a search for the word
# finds only live uses.
OLD_RELEASE = "release" + "_decision"


def _text() -> str:
    return REF.read_text(encoding="utf-8")


def _section(heading: str) -> str:
    """The ``## <heading ...>`` section up to the next ``## `` heading, as prose:
    hand-wrapping is not part of the contract, so whitespace is collapsed."""
    text = _text()
    match = re.search(rf"^## [0-9]+\. {re.escape(heading)}.*$", text, re.M)
    assert match, f"no section starting {heading!r}"
    end = re.search(r"^## ", text[match.end() :], re.M)
    body = (
        text[match.start() : match.end() + end.start()]
        if end
        else text[match.start() :]
    )
    return " ".join(body.split())


# --- file and sections ----------------------------------------------------------


def test_the_ref_exists_and_the_script_it_names_is_a_file():
    assert REF.is_file()
    assert (SKILL_DIR / "scripts" / "set-draft-state.sh").is_file()


def _subsection(heading: str) -> str:
    """The ``### <heading>`` part of the Checkpoint section, whitespace collapsed."""
    text = _text()
    match = re.search(rf"^### {re.escape(heading)}.*$", text, re.M)
    assert match, f"no subsection starting {heading!r}"
    end = re.search(r"^##+ ", text[match.end() :], re.M)
    body = (
        text[match.start() : match.end() + end.start()]
        if end
        else text[match.start() :]
    )
    return " ".join(body.split())


@pytest.mark.parametrize(
    "heading",
    ["Engage", "Pre-push", "Checkpoint", "Exit report", "Resume", "Probe table"],
)
def test_the_ref_has_a_section_for_each_step(heading):
    assert _section(heading).strip()


@pytest.mark.parametrize(
    "heading", ["Checkpoint", "Final release", "Post-ready window"]
)
def test_the_checkpoint_section_has_a_part_for_each_moment(heading):
    assert _subsection(heading).strip()


def test_the_title_names_the_merge_guard():
    assert "merge guard" in _text().splitlines()[0].lower()


# --- the shared command rules ---------------------------------------------------


def test_fenced_commands_start_with_an_allowed_program_or_an_existing_script():
    lines = [line.strip() for _n, line in _command_lines(REF) if line.strip()]
    assert lines, "the ref has no fenced command"
    for line in lines:
        first = line.split()[0]
        if first.startswith("scripts/"):
            assert (SKILL_DIR / first).is_file(), first
        else:
            assert first in ALLOWED_PROGRAMS, line


def test_every_gh_line_of_the_ref_is_repo_scoped():
    offenders = [
        f"{number}: {line.strip()}"
        for number, line in _command_lines(REF)
        if _GH_CMD.search(line) and not _repo_scoped(line)
    ]
    assert not offenders, offenders


def test_the_ref_carries_no_source_path_python_fence_or_line_pointer():
    text = _text()
    assert "src/superclaude" not in text
    assert "```python" not in text
    assert re.search(r"\.(py|md|sh):[0-9]+", text) is None


def test_the_ref_names_no_force_or_push_form():
    """The script flips the draft flag only; the ref never tells anyone to push."""
    assert re.search(r"\bgit push\b", _text()) is None


# --- the single minting place ---------------------------------------------------


def test_the_cycle_id_is_minted_only_in_the_engage_section():
    text = _text()
    assert text.count("fix_cycle_id(") == 1
    assert "fix_cycle_id(" in _section("Engage")
    engage = _section("Engage")
    assert "single place" in engage
    assert "`fix-<n>`" in engage and "`ci-<n>`" in engage
    for event in (
        "push_decision",
        "push_initiated",
        "push_completed",
        "rereview_requested",
    ):
        assert event in engage, event


# --- the phrases the protocol must state ----------------------------------------


def test_engage_names_the_ownership_record_at_create_or_attach():
    engage = _section("Engage")
    assert "The guard engages once per run, at the start" in engage
    assert "(`--draft` at create)" in engage
    assert "attaches to an existing PR with `--pr <N>`" in engage
    assert "`purpose` `created_draft`" in engage and "`purpose` `attach`" in engage
    assert "`original_is_draft` false" in engage
    assert "Medium-or-higher routed-finding trigger" not in engage
    assert "a guard held under `run` never rebinds" in engage


def test_engage_failure_halts_before_any_edit_with_the_pinned_reason():
    engage = _section("Engage")
    assert (
        "`terminal_halted` reason `draft_guard_unavailable` before any edit" in engage
    )
    assert "unreadable timeline at engage" in engage


def test_unpublished_or_uncertain_exits_leave_the_pr_draft_and_report_held():
    report = _section("Exit report")
    assert "leaves the PR draft and reports `held`" in report
    assert "unpublished or uncertain work" in report
    assert "clear command" in report


def test_pre_push_halts_on_a_pr_that_is_not_open():
    pre_push = _section("Pre-push")
    assert "`OPEN`" in pre_push
    assert "`pr_not_open`" in pre_push
    assert "before `push_decision`" in pre_push
    assert "`disabled`" in pre_push


def test_the_final_release_is_the_only_release_and_runs_after_wave_8b_and_the_ci_wait():
    text = _text()
    final = _subsection("Final release")
    assert "the only place where the skill makes a ready call" in final
    assert "`mergeable` re-read" in final
    assert final.index("Disposition replies (Wave 8b)") < final.index("**Decide**")
    assert final.index("**Evidence.**") < final.index("**Decide**")
    assert "Retry once" in final and "`changed: false`" in final
    assert "`head_matches`" in final
    assert "The skill never merges and never enables auto-merge." in " ".join(
        text.split()
    )
    # No other part of the ref runs a ready call: the script line of section 1 and
    # the Final release part are the only places that spell `--to ready`.
    raw = text[text.index("### Final release") : text.index("### Post-ready window")]
    outside = text.replace(raw, "")
    assert outside.count("--to ready") == 1, "only the section 1 command block"
    assert OLD_RELEASE not in text.replace("final_" + OLD_RELEASE, "")
    resume = _section("Resume")
    assert "the ready call is reached only through the Final release section" in resume


def test_the_checkpoint_never_releases_and_the_window_is_not_a_state():
    checkpoint = _subsection("Checkpoint")
    assert "A checkpoint never marks the PR ready" in checkpoint
    for site in ("end of Wave 3", "pre-push head guard", "`push_completed`", "CI wait"):
        assert site in checkpoint, site
    window = _subsection("Post-ready window")
    assert "no state-machine edge, no new state" in window
    assert "S2_CLASSIFY" in window
    assert "(5, 10, 20 seconds)" in window
    assert "ready, not clean, not re-drafted: timeline_unreadable" in window


def test_the_window_needs_a_clean_ci_and_counts_a_failing_check_as_a_finding():
    window = _subsection("Post-ready window")
    assert "CI not `polling`" not in window
    step3 = window[window.index("3. CI:") : window.index("4. New findings")]
    assert "`findings` (a failing check) counts as one finding for step 5" in step3
    assert "the verified-Medium filter of step 4 does not apply" in step3
    assert "Only `clean`" in step3
    assert "CI classified `clean` (or proven vacuous) on the final head" in window


def test_a_pending_redraft_on_a_live_draft_is_engaged_and_the_ref_says_so():
    window = _subsection("Post-ready window")
    assert "A live draft whose re-draft is still pending" in window
    assert "the idempotent `--to draft` answers `changed: false`" in window
    assert "`already_draft` (a live draft with no pending re-draft)" in window
    assert "two failed draft calls and the live PR is still ready" in window
    resume = _section("Resume")
    assert "the answer is still `ENGAGE`" in resume


def test_the_security_review_row_names_its_four_values_and_holds_any_other():
    final = _subsection("Final release")
    for value in ("answered", "pending", "unobservable", "absent"):
        assert f"`{value}`" in final, value
    assert "any other value is unknown and holds `security_review_unknown`" in final
    # issue 1047: the value comes from the completed marker of the head on a fresh poll
    for phrase in (
        "`codex_security_review(payload, contract, current_head_sha=<live head>)`",
        "one fresh comment poll taken right before the evidence is built",
        "`codex-security-review:v1` marker",
        "full `headSha` names the live head",
        # the fresh poll is also read for open bot threads, which the marker helper ignores
        "`codex_security_review` reads comments and ignores threads",
        "`fresh_poll_evidence(payload, contract, current_head_sha=<live head>, logged_unanswered=<the run-log count>, dispositioned_thread_ids=<the run log's resolved_thread_ids>)`",
        # isResolved alone is not trusted: the PR opener can resolve a late thread
        "`isResolved` alone is not trusted",
        "this run recorded resolving it",
        "which returns `(security_review, threads_unanswered)`",
        "never read one value without the other",
        "holds `threads_unanswered_unknown`",
    ):
        assert phrase in final, phrase


def test_resume_runs_below_ordinal_3_and_with_the_flag_off_and_uses_published():
    resume = _section("Resume")
    assert (
        "also runs on `--resume` below ordinal 3 and with `--merge-guard off`" in resume
    )
    assert "`published`" in resume
    assert "held_cycle_published" in resume
    for branch in ("`landed`", "`not_landed`", "`ambiguous`"):
        assert branch in resume, branch
    for reason in ("`resume_reconciled`", "`not_applied`", "`ambiguous`"):
        assert reason in resume, reason
    assert "`target_sha`" in resume


def test_the_l2_line_is_not_copied_into_the_ref():
    assert "still mergeable" not in _text()


# --- drift guards against the pure module ---------------------------------------


def test_every_core_function_the_ref_names_exists_in_the_module():
    text = _text()
    names = set(
        re.findall(
            r"\b(engage_decision|checkpoint_decision|final_release_decision|"
            r"post_ready_outcome|post_ready_decision|resume_decision|"
            r"classify_toggles|guard_status|fix_cycle_id|next_cycle_number|"
            r"pending_requests|held_cycle_published|fold_draft_guard|"
            + OLD_RELEASE
            + r")\b",
            text,
        )
    )
    assert names >= {
        "engage_decision",
        "checkpoint_decision",
        "final_release_decision",
        "post_ready_outcome",
        "post_ready_decision",
        "resume_decision",
        "classify_toggles",
        "guard_status",
        "fix_cycle_id",
        "next_cycle_number",
        "pending_requests",
        "held_cycle_published",
    }
    # The old per-cycle release is not part of the whole-run contract.
    assert OLD_RELEASE not in names
    for name in names:
        assert callable(getattr(mg, name)), name


def test_every_action_name_in_the_tables_is_a_guard_action():
    members = {member.name for member in mg.GuardAction}
    # `OPEN` is a PR state, the only other upper-case token the ref uses.
    named = set(re.findall(r"`([A-Z][A-Z_]+)`", _text())) - {"OPEN"}
    assert named, "the ref names no action"
    assert named <= members, named - members


def test_every_reason_the_ref_names_is_returned_by_the_module():
    source = Path(mg.__file__).read_text(encoding="utf-8")
    for reason in (
        "mode_off",
        "ordinal",
        "conflict_cycle",
        "pr_not_open",
        "read_failed",
        "timeline_unreadable",
        "head_mismatch",
        "held_through_redrive",
        "ambiguous_remote_tip",
        "ownership_unproven",
        "resume_reconciled",
        "created_draft_confirmed",
        "not_applied",
        "already_draft",
        "already_held",
        "user_override",
        "guard_unsettled",
        "held_ok",
        "finalized",
        "not_held",
        "auto_merge_armed",
        "expected_head_unknown",
        "ci_green_sha_unknown",
        "push_unconfirmed",
        "redraft_without_progress",
        "threads_blocking",
        "threads_unanswered",
        "finalized_resume",
        "redraft_resume",
        "redraft_failed",
        "not_final",
        "not_owned",
        "cycle_rebound",
    ):
        assert f'"{reason}"' in source, reason
        assert f"`{reason}`" in _text() or reason in _text(), reason


def test_the_ref_lists_every_guard_status_value():
    table = _section("Exit report")
    for value in ("off", "released", "held", "user_override", "unavailable"):
        assert f"| `{value}` |" in table, value


# --- the ref states what the code does (found by review) -------------------------


@pytest.mark.parametrize(
    "name",
    [
        "engage_decision",
        "checkpoint_decision",
        "final_release_decision",
        "post_ready_outcome",
        "post_ready_decision",
        "resume_decision",
    ],
)
def test_the_calls_are_written_with_keyword_arguments_that_match_the_signature(name):
    """The decision functions take keyword arguments only, so a call written
    positionally in the ref would raise TypeError; every required parameter is named."""
    function = getattr(mg, name)
    parameters = inspect.signature(function).parameters
    assert all(p.kind is inspect.Parameter.KEYWORD_ONLY for p in parameters.values())
    match = re.search(rf"`{name}\(([^`]*)\)`", " ".join(_text().split()))
    assert match, name
    written = [part.strip() for part in match.group(1).split(",")]
    assert all(part.endswith("=...") for part in written), written
    names = {part[:-4] for part in written}
    required = {
        n for n, p in parameters.items() if p.default is inspect.Parameter.empty
    }
    assert required <= names <= set(parameters), (required, names)
    assert "keyword arguments only" in _text().replace("\n", " ")


def test_resume_below_ordinal_3_reports_and_does_not_reconcile():
    """Row 2 answers before row 3, so an unsettled request is left as it is."""
    resume = _section("Resume")
    assert "row 2 below answers first" in resume
    assert "an unsettled request is not reconciled there" in resume
    assert "an unsettled request is left as it is" in resume
    assert "Unsettled requests are always reconciled first" not in _text()
    pending = [{"to": "draft", "event_type": "draft_guard_requested"}]
    guard = {
        "phase": "engage_pending",
        "owned_draft": False,
        "baseline": 0,
        "run_toggles": 0,
        "unsettled": 1,
    }
    for mode, ordinal in (("off", 3), ("draft", 2)):
        decision = mg.resume_decision(
            mode=mode,
            ordinal=ordinal,
            guard=guard,
            read=None,
            pending=pending,
            dangling_branch=None,
            published=False,
        )
        assert decision.action == mg.GuardAction.REPORT_HELD, (mode, ordinal)


def test_only_a_failed_or_incomplete_read_halts_at_engage():
    """Events missing from a complete read classify `unreadable` but do not halt engage."""
    section = _section("Foreign toggle")
    assert "only a failed or incomplete read halts" in section
    assert "events missing from a complete read are not a halt at engage" in section
    guard = {
        "phase": "engage_pending",
        "owned_draft": False,
        "baseline": 0,
        "run_toggles": 2,
        "unsettled": 0,
        "failed_mutations": 0,
    }
    complete = mg.GuardRead(
        ok=True, state="OPEN", is_draft=False, transitions=1, complete=True
    )
    assert mg.classify_toggles(guard, complete) == "unreadable"
    decision = mg.engage_decision(
        mode=mg.GuardMode.DRAFT,
        ordinal=3,
        cycle_id="fix-2",
        guard=guard,
        read=complete,
    )
    assert decision.action == mg.GuardAction.ENGAGE
    incomplete = mg.GuardRead(
        ok=True, state="OPEN", is_draft=False, transitions=None, complete=False
    )
    halted = mg.engage_decision(
        mode=mg.GuardMode.DRAFT,
        ordinal=3,
        cycle_id="fix-2",
        guard=guard,
        read=incomplete,
    )
    assert halted.action == mg.GuardAction.HALT_UNAVAILABLE
    assert halted.reason == "timeline_unreadable"


def test_a_draft_guard_unavailable_halt_reports_unavailable():
    """With no request appended (the engage read failed) the folded state is empty and
    `guard_status` says `unavailable` too, in agreement with the halt reason the ref
    states."""
    report = _section("Exit report")
    assert "reason `draft_guard_unavailable` reports `unavailable`" in report
    assert "whatever `guard_status` returns" in report
    assert mg.guard_status(None, mg.GuardMode.DRAFT, 3) == "unavailable"


# --- the SKILL.md wiring (Wave 0 hook, flag row, output row, wave line) ----------

SKILL = SKILL_DIR / "SKILL.md"
L2_LINE = "PR #N is still mergeable; this run's fixes are local only."
OFF_LINE = "Remediation is unprotected: --merge-guard off."
WAVE0_START = "- **Wave 0 merge-guard hook"
WAVE1_START = "- **Wave 1 (L1+):**"
# The whole bullet is pinned: any added or changed wording, in the heading, the loading
# sentence or the `off` sentence, is caught without a list of words to look for.
WAVE0_HEADING = "- **Wave 0 merge-guard hook (every ordinal, both modes):**"
WAVE0_LOADING = (
    "on `--resume`, or when the run log already holds guard events "
    "(`draft_guard_requested` or `draft_guard_settled`), load `refs/merge-guard.md` "
    "(Exit report and Resume) before Wave 1 and before any edit, release or re-trigger, "
    "and follow its Resume rows, so a PR left held by an earlier run is reported, or "
    "its post-ready window reopened, first."
)
WAVE0_OFF = (
    f'At L3 with `--merge-guard off`, print "{OFF_LINE}" once and make no '
    "draft-state call."
)
WAVE0_BULLET = " ".join((WAVE0_HEADING, WAVE0_LOADING, WAVE0_OFF))


def _skill() -> str:
    return SKILL.read_text(encoding="utf-8")


def _wave0_problems(text: str) -> list[str]:
    """Everything wrong with the Wave 0 guard bullet of a SKILL.md text."""
    lines = text.splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith(WAVE0_START)]
    wave1 = [i for i, line in enumerate(lines) if line.startswith(WAVE1_START)]
    if len(starts) != 1 or len(wave1) != 1:
        return ["the Wave 0 guard bullet or the Wave 1 bullet is missing or repeated"]
    bullet = lines[starts[0]]
    problems = []
    if starts[0] > wave1[0]:
        problems.append("the bullet sits after the Wave 1 bullet")
    for need in (
        "`--resume`",
        "when the run log already holds guard events",
        "before any edit, release or re-trigger",
        "`refs/merge-guard.md`",
        "its Resume rows",
        OFF_LINE,
    ):
        if need not in bullet:
            problems.append(f"the bullet lacks {need!r}")
    if bullet != WAVE0_BULLET:
        problems.append(
            "the bullet differs from the pinned ungated text (a gate or edit)"
        )
    return problems


def test_the_wave0_bullet_is_flat_early_and_ungated():
    assert _wave0_problems(_skill()) == []


def test_the_pinned_wave0_text_names_no_gate():
    """The pin itself must not be a gated bullet: strip the three parts that may name
    an ordinal, L3 or the draft events, then scan what is left."""
    assert "every ordinal, both modes" in WAVE0_HEADING
    rest = WAVE0_BULLET
    for part in (
        WAVE0_HEADING,
        WAVE0_OFF,
        "draft_guard_requested",
        "draft_guard_settled",
    ):
        assert rest.count(part) == 1, part
        rest = rest.replace(part, "")
    assert not re.search(
        r"\bL\d\b|level|ordinal|monitor|draft|mode|only|tier", rest, re.I
    ), rest


def test_the_wave0_check_fails_on_each_way_the_bullet_can_go_wrong():
    text = _skill()
    lines = text.splitlines()
    index = next(i for i, line in enumerate(lines) if line.startswith(WAVE0_START))
    wave1 = next(i for i, line in enumerate(lines) if line.startswith(WAVE1_START))
    moved = (
        lines[:index]
        + lines[index + 1 : wave1 + 1]
        + [lines[index]]
        + lines[wave1 + 1 :]
    )
    assert any("after the Wave 1" in p for p in _wave0_problems("\n".join(moved)))
    off_removed = text.replace(OFF_LINE, "")
    assert off_removed != text
    assert any("lacks" in p for p in _wave0_problems(off_removed))
    edits = [
        ("(every ordinal, both modes)", "(L3 only)"),
        ("(every ordinal, both modes)", "(draft mode)"),
        (
            "or when the run log already holds",
            "at level 3, or when the run log already holds",
        ),
        (
            "or when the run log already holds",
            "at L3, or when the run log already holds",
        ),
        (
            "or when the run log already holds",
            "when the PR is a draft, or when the run log already holds",
        ),
        (
            "or when the run log already holds",
            "with --monitor 3, or when the run log already holds",
        ),
        (
            "or when the run log already holds",
            "once the PR is marked ready for review, or when the run log already holds",
        ),
        (
            "At L3 with `--merge-guard off`",
            "At L3 in draft mode with `--merge-guard off`",
        ),
    ]
    for old, new in edits:
        assert old in text, old
        gated = text.replace(old, new, 1)
        assert gated != text, new
        assert any("gate" in p for p in _wave0_problems(gated)), new
    # Every word position of the real bullet, heading and `off` sentence included: an
    # insertion in the first words also breaks the bullet's start, which is a problem too.
    words = WAVE0_BULLET.split(" ")
    for i in range(len(words)):
        for phrase in ("in draft mode", "at L3 only"):
            mutated = " ".join(words[:i] + [phrase] + words[i:])
            gated = text.replace(WAVE0_BULLET, mutated, 1)
            assert gated != text, (i, phrase)
            assert _wave0_problems(gated), (i, phrase)


def test_the_flag_row_follows_the_conflict_flag_and_matches_the_parser():
    from superclaude.pr_submit.fsm import build_arg_parser

    rows = [line for line in _skill().splitlines() if line.startswith("| `--")]
    names = [row.split("|")[1].strip() for row in rows]
    assert "`--merge-guard {draft,off}`" in names
    assert names.index("`--merge-guard {draft,off}`") == (
        names.index("`--conflict-max-tier {0,1,2}`") + 1
    )
    row = rows[names.index("`--merge-guard {draft,off}`")]
    assert "default `draft`" in row and "No effect below L3" in row
    action = next(
        a for a in build_arg_parser()._actions if "--merge-guard" in a.option_strings
    )
    assert list(action.choices) == ["draft", "off"]


def test_the_output_row_lists_every_status_and_carries_the_l2_line_in_skill_md():
    text = _skill()
    rows = [line for line in text.splitlines() if line.startswith("| `merge_guard` |")]
    assert len(rows) == 1
    for value in ("off", "released", "held", "user_override", "unavailable"):
        assert f"`{value}`" in rows[0], value
    assert L2_LINE in rows[0]
    assert L2_LINE in text
    assert L2_LINE not in _text()
    contract = text.index("## Output Contract")
    assert contract < text.index(rows[0]) < text.index("## Wave / Phase Structure")


def test_the_wave_structure_has_one_guard_line_before_wave_1():
    fences = _skill().split("```text")[1:]
    block = next(f for f in fences if "\nWave 0:" in f).split("```", 1)[0].splitlines()
    guard = [i for i, line in enumerate(block) if line.startswith("Wave 0d:")]
    wave1 = [i for i, line in enumerate(block) if line.startswith("Wave 1:")]
    assert len(guard) == 1 and len(wave1) == 1 and guard[0] < wave1[0]
    assert "refs/merge-guard.md" in block[guard[0]] and "--resume" in block[guard[0]]


def test_the_new_skill_lines_name_no_gh_write_no_python_and_no_second_ref_rule():
    text = _skill()
    new = [
        line
        for line in text.splitlines()
        if "merge-guard" in line or "merge_guard" in line
    ]
    assert len(new) >= 4
    for line in new:
        assert "gh pr" not in line and "gh api" not in line, line
        assert "evidence-validator" not in line and "conflict-intent.md" not in line, (
            line
        )
    assert text.count("```python") == 1
    assert "src/superclaude" not in text


# --- the Wave 3, Wave 6 and Wave 8 guard bullets and the state-machine overlay ----

STATE_MACHINE = SKILL_DIR / "refs" / "state-machine.md"
GATE = "(L3 with `--merge-guard draft` only)"
# Literal starts of the two sentences this plan must leave byte-identical (the "Pinned
# literal starts" of the pre-build record); compared as constants, not with git history.
S5A_START = (
    "**S5a re-trigger (FR-8):** load `refs/review-retrigger.md`; a push does NOT "
    "auto-trigger a re-review by either bot — AFTER resolve, and ONLY when this cycle "
    "applied edits (`applied_edits > 0`) or is a Tier 2 merge cycle (push kind `merge`; "
    "`superclaude.pr_submit.fsm.should_retrigger`), post **one re-trigger comment per "
    "present reviewer** BEFORE re-entering the S5 poll:"
)
PREPUSH_SENTENCE = (
    "**Pre-push head guard, before `push_decision`:** re-read "
    '`gh pr view <N> --repo "${REPO:?}" --json headRefName,headRefOid,isCrossRepository` '
    "and require `pr_head_ok(<local branch>, pre_push_sha, headRefName, headRefOid, "
    "isCrossRepository)` and `headRefName == HEAD_BRANCH`."
)
WAVE6_LINE_START = "- **Wave 6 (L3 only):**"


def _guard_bullet(text: str, wave: int) -> str | None:
    prefix = f"- **Wave {wave} merge guard "
    found = [line for line in text.splitlines() if line.startswith(prefix)]
    return found[0] if len(found) == 1 else None


def _bullet_problems(text: str, wave: int, required: tuple[str, ...]) -> list[str]:
    bullet = _guard_bullet(text, wave)
    if bullet is None:
        return [f"the Wave {wave} guard bullet is missing or repeated"]
    problems = []
    for need in (GATE, "load `refs/merge-guard.md`", *required):
        if need not in bullet:
            problems.append(f"the Wave {wave} bullet lacks {need!r}")
    return problems


WAVE3_NEEDS = (
    "nothing engages here",
    "run the checkpoint",
    "`checkpoint_decision`",
    "it never marks the PR ready",
    "the single place that mints the cycle id",
    "kind `ci` for a CI-fix cycle",
    "a guard held under `run` never rebinds",
)
WAVE6_NEEDS = (
    "Pre-push runs at the pre-push head guard step before `push_decision`",
    "`pr_not_open`",
    "After `push_completed`",
    "run the checkpoint, and only then reply, resolve and the S5a re-trigger",
    "nothing in Wave 6 marks the PR ready",
    "print the clear command from the ref",
)
WAVE8_NEEDS = (
    "Run the checkpoint at the start of the CI wait",
    "mints its id with kind `ci` (cycle id `ci-<n>`)",
    "makes no engage",
    "the checkpoint after its `push_completed` runs before the CI re-poll",
)


def _case_insensitive_start(text: str, phrase: str) -> str:
    """The text with `phrase` removed once, tolerating a capital letter at its start."""
    for variant in (phrase, phrase[0].upper() + phrase[1:]):
        if variant in text:
            return text.replace(variant, "", 1)
    raise AssertionError(phrase)


@pytest.mark.parametrize(
    ("wave", "needs"), [(3, WAVE3_NEEDS), (6, WAVE6_NEEDS), (8, WAVE8_NEEDS)]
)
def test_each_guard_bullet_is_gated_and_states_its_sentences(wave, needs):
    text = _skill()
    assert _bullet_problems(text, wave, needs) == []
    bullet = _guard_bullet(text, wave)
    # The bullet is a new physical line after the pinned wave line, never inside it.
    assert bullet and bullet.startswith(f"- **Wave {wave} merge guard {GATE}:**")


@pytest.mark.parametrize(
    ("wave", "needs"), [(3, WAVE3_NEEDS), (6, WAVE6_NEEDS), (8, WAVE8_NEEDS)]
)
def test_each_guard_bullet_test_fails_when_a_phrase_or_the_bullet_is_removed(
    wave, needs
):
    text = _skill()
    bullet = _guard_bullet(text, wave)
    assert bullet
    for need in (GATE, "load `refs/merge-guard.md`", *needs):
        mutated = text.replace(bullet, _case_insensitive_start(bullet, need), 1)
        assert mutated != text, need
        assert _bullet_problems(mutated, wave, needs), need
    assert _bullet_problems(text.replace(bullet, ""), wave, needs)


def test_the_wave3_and_wave8_bullets_no_longer_engage_on_a_routed_finding():
    """The first engage is at create or attach: no routed-finding trigger remains."""
    text = _skill()
    for wave in (3, 8):
        bullet = _guard_bullet(text, wave)
        assert bullet
        assert "routed-finding trigger" not in bullet
        assert "engage the guard only when" not in bullet
        assert "engages the guard" not in bullet
    wave3 = _guard_bullet(text, 3)
    assert wave3 and "nothing engages here" in wave3
    assert "routed-finding trigger" not in text
    assert "Release runs after `push_completed`" not in text


def test_the_wave6_bullet_puts_pre_push_before_the_checkpoint_before_the_rest():
    bullet = _guard_bullet(_skill(), 6)
    assert bullet
    assert bullet.index("Pre-push runs") < bullet.index("run the checkpoint")
    assert bullet.index("run the checkpoint") < bullet.index(
        "reply, resolve and the S5a re-trigger"
    )


def _skill_line(prefix: str) -> str:
    lines = [line for line in _skill().splitlines() if line.startswith(prefix)]
    assert len(lines) == 1, prefix
    return lines[0]


def test_the_plan_gate_bullet_states_the_attach_order_and_the_create_command_is_draft():
    gate = _skill_line("- **Wave 0 plan gate")
    assert "a `--pr <N>` attach runs the guard's engage before this gate" in gate
    assert "a created PR is opened after the gate, as a draft" in gate
    assert "merge-guard" not in gate and "merge_guard" not in gate
    zero = _skill_line("- **Wave 0 (all ordinals):**")
    assert (
        'gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}"'
        in zero
    )
    assert "(at L3 with the guard on the command also carries `--draft`" in zero
    assert zero.count("--draft") == 1
    engage = _skill_line("- **Wave 0 create-or-attach engage")
    assert "(L3 with `--merge-guard draft` only)" in engage
    assert "On `--pr <N>` this runs before the plan gate" in engage
    text = _skill()
    assert text.index(engage) < text.index(_skill_line("- **Wave 0 head binding"))


def test_the_final_release_text_in_skill_md_states_once_after_the_ci_wait():
    final = _skill_line("- **Wave 8b")
    assert "(L3 with `--merge-guard draft` only;" in final
    assert (
        "the final release happens once, after the CI wait and the `mergeable` re-read"
        in final
    )
    assert "`source=post_ready`" in final and "no state change" in final
    assert "never merges and never enables auto-merge" in final
    skill = _skill()
    assert re.search(r"gh pr merge|--auto|--admin", skill) is None
    trigger = _skill_line("- **Wave 1 initial triggers")
    assert 'rereview_requested{cycle_id:"run", reviewer, timestamp}' in trigger
    assert "`rebuild_state` count skips cycle `run`" in trigger
    assert "the reserved cycle `run`" in skill


def test_the_output_table_has_the_new_disclosure_rows():
    skill = _skill()
    for field in (
        "merge_guard_live",
        "final_head_reviewed",
        "unverified_medium_plus_count",
    ):
        assert (
            len([x for x in skill.splitlines() if x.startswith(f"| `{field}` |")]) == 1
        )
    assert "Wave 0e:" in skill and "Wave 8b:" in skill


def test_the_wave8_text_names_the_ci_kind_and_the_ci_cycle_id():
    bullet = _guard_bullet(_skill(), 8)
    assert bullet and "kind `ci`" in bullet and "`ci-<n>`" in bullet


def test_the_s5a_and_pre_push_sentences_are_byte_identical_to_the_recorded_text():
    text = _skill()
    wave6 = [line for line in text.splitlines() if line.startswith(WAVE6_LINE_START)]
    assert len(wave6) == 1
    for sentence in (S5A_START, PREPUSH_SENTENCE):
        assert text.count(sentence) == 1, sentence[:40]
        assert sentence in wave6[0], sentence[:40]
    # The new bullet is its own line: it never sits inside the pinned Wave 6 line.
    assert "merge guard" not in wave6[0]


def test_the_state_machine_overlay_says_guard_phases_are_folded_values():
    from superclaude.pr_submit.fsm import MonitorState

    text = STATE_MACHINE.read_text(encoding="utf-8")
    start = text.index("### 5.2e Merge guard overlay")
    note = text[start : text.index("## 5.3 G-push")]
    prose = " ".join(note.split())
    assert "are not `MonitorState` members" in prose
    assert "folded values" in prose and "`refs/merge-guard.md`" in prose
    assert "never changes the FSM state" in prose
    assert "post-ready window" in prose and "SKILL-owned like the CI phase" in prose
    assert "adds no state or transition" in prose
    for phase in mg.Phase:
        assert f"`{phase.name}`" in prose, phase
        assert phase.name not in MonitorState.__members__
    assert re.search(r"\bgh\b|\bgit\b", note) is None


# --- the command file (argument hint, Options row, "Merge guard" section) ---------

COMMAND = REPO_ROOT / "src" / "superclaude" / "commands" / "pr-submit.md"
CLEAR_COMMAND = "gh pr ready <N> --repo <checked-owner/name>"


def _command() -> str:
    return COMMAND.read_text(encoding="utf-8")


def _command_section() -> str:
    text = _command()
    start = text.index("## Merge guard")
    return " ".join(text[start : text.index("\n## ", start + 1)].split())


def test_the_command_argument_hint_names_the_flag_after_the_conflict_flag():
    hint = next(
        line for line in _command().splitlines() if line.startswith("argument-hint:")
    )
    assert "[--merge-guard {draft,off}]" in hint
    assert hint.index("--conflict-max-tier") < hint.index("--merge-guard")


def test_the_command_options_row_has_the_flag_default_and_off_line():
    rows = [
        line for line in _command().splitlines() if line.startswith("| `--merge-guard")
    ]
    assert len(rows) == 1
    row = rows[0]
    assert row.startswith("| `--merge-guard {draft,off}` | draft |")
    assert "Effective only at `--monitor 3`" in row
    assert OFF_LINE in row


def test_the_command_flag_appears_in_the_hint_the_row_and_the_section_heading():
    lines = [
        n for n, line in enumerate(_command().splitlines()) if "merge-guard" in line
    ]
    kinds = {
        "hint": any(
            _command().splitlines()[n].startswith("argument-hint:") for n in lines
        ),
        "row": any(
            _command().splitlines()[n].startswith("| `--merge-guard") for n in lines
        ),
        "heading": any(
            _command().splitlines()[n].startswith("## Merge guard") for n in lines
        ),
    }
    assert all(kinds.values()), kinds


def test_the_command_section_states_default_on_clear_command_and_unverified_gates():
    section = _command_section()
    assert section.startswith("## Merge guard (`--merge-guard`)")
    assert "on by default (`draft`) and acts only at `--monitor 3`" in section
    assert CLEAR_COMMAND in _command()
    assert "at create or attach" in section and "only at the final decision" in section
    assert "once per fix cycle" not in section
    assert "routed to a fix" not in section
    assert "No fix cycle, push, reply or re-trigger makes the PR ready" in section
    assert "ready, not clean" in section
    assert "`merge_guard: held`" in section
    assert (
        "never marks the PR ready" in section and "`draft_guard_unavailable`" in section
    )
    assert "release gates G4 and G5" in section
    assert "observed, on this fork" in section
    assert (
        "Still unverified: Augment's draft behaviour, that a draft blocks a merge"
        in section
    )
    assert "the PR body states these open parts of gate G4" in section
    assert "`isDraft` is the reliable draft signal" in section
    assert "src/superclaude" not in _command()
    assert "## Unattended mode" not in _command()


def test_the_command_clear_command_is_one_repo_scoped_fenced_line():
    fenced = [line.strip() for _n, line in _command_lines(COMMAND) if line.strip()]
    assert CLEAR_COMMAND in fenced
    assert all(_repo_scoped(line) for line in fenced if _GH_CMD.search(line))


# --- the user guides ---------------------------------------------------------------

GUIDES = REPO_ROOT / "docs" / "user-guide"


def test_the_user_guides_document_the_flag_the_clear_command_and_the_open_gate():
    commands = " ".join((GUIDES / "commands.md").read_text(encoding="utf-8").split())
    flags = (GUIDES / "flags.md").read_text(encoding="utf-8")
    assert "[--merge-guard {draft,off}]" in commands
    assert "**Merge guard:** `--merge-guard` defaults to `draft`" in commands
    assert "acts only at monitor `3`" in commands
    assert "`gh pr ready <N> --repo <REPO>`" in commands
    assert "`merge_guard: held`" in commands
    assert "observed, on this fork" in commands
    assert (
        "Not verified: Augment's draft behaviour, that a draft blocks a merge"
        in commands
    )
    assert "Read `isDraft` to tell a draft from a ready PR" in commands
    assert OFF_LINE in commands
    row = next(
        line for line in flags.splitlines() if line.startswith("| `--merge-guard`")
    )
    assert "`draft` (default)" in row and "`off`" in row
    assert "from create or attach until the final decision" in row
    prose = " ".join(flags.split())
    for limit in (
        "no compare-and-set",
        "a same-direction toggle by a person during an uncertain call looks like the run's own",
        "concurrent guard writers are unsupported",
        "`--merge-guard off` is its supported path",
    ):
        assert limit in prose and limit in commands, limit
    assert (
        "from the moment the run creates it or attaches to it until the final decision"
        in commands
    )
    assert "once per fix cycle" not in commands + prose
    names = [
        line.split("|")[1].strip()
        for line in flags.splitlines()
        if line.startswith("| `--")
    ]
    assert names.index("`--merge-guard`") == names.index("`--conflict-max-tier`") + 1


def test_the_other_refs_state_the_run_cycle_the_window_and_the_disposition_replies():
    refs = SKILL_DIR / "refs"
    retrigger = " ".join((refs / "review-retrigger.md").read_text("utf-8").split())
    loop = " ".join((refs / "loop-guard.md").read_text("utf-8").split())
    machine = " ".join((refs / "state-machine.md").read_text("utf-8").split())
    replies = " ".join((refs / "thread-reply.md").read_text("utf-8").split())
    assert (
        "reserved cycle `run` and are excluded from `rereview_request_count`"
        in retrigger
    )
    assert "posted while the PR is still a draft" in retrigger
    assert (
        "reserved cycle `run`, which is excluded from `rereview_request_count`" in loop
    )
    assert "an event whose `cycle_id` is the reserved cycle `run` is skipped" in loop
    assert (
        "post-ready window after the final ready call is SKILL-owned like the CI phase"
        in machine
    )
    assert "adds no state or transition" in machine
    for text in (
        "not changed: Low/Nit, report-only",
        "not established: <what was checked>",
        'never "fixed"',
        "except a verified Medium-or-higher finding that was not fixed",
        "Threads written by people are never findings and never gate",
        "cite the fix SHA",
    ):
        assert text in replies, text
    for zero_token in (refs / "state-machine.md", refs / "loop-guard.md"):
        assert re.search(r"\bgh\b|\bgit\b", zero_token.read_text("utf-8")) is None, (
            zero_token.name
        )


def test_no_edited_file_keeps_the_per_cycle_trigger_wording():
    files = [
        SKILL_DIR / "refs" / name
        for name in (
            "review-retrigger.md",
            "loop-guard.md",
            "state-machine.md",
            "thread-reply.md",
            "merge-guard.md",
        )
    ] + [COMMAND, GUIDES / "commands.md", GUIDES / "flags.md", SKILL]
    for path in files:
        text = " ".join(path.read_text("utf-8").split())
        assert "once per fix cycle" not in text, path.name
        assert "routed-finding trigger" not in text, path.name


def test_the_user_guides_document_the_frozen_head_flag():
    """Issue 1276: both user guides document `--frozen-head`: the syntax line, the typed
    command, what it clamps and skips, that fixes go elsewhere, and the resume caveat."""
    commands = " ".join((GUIDES / "commands.md").read_text(encoding="utf-8").split())
    flags = (GUIDES / "flags.md").read_text(encoding="utf-8")
    assert "[--frozen-head]" in commands
    assert "**Frozen head:**" in commands
    assert (
        "/sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch>"
        in commands
    )
    assert "caps the effective monitor at 1 (0 stays 0)" in commands
    assert "forces `--conflict-max-tier` to 0 and skips the plan gate" in commands
    assert "Its report says the head is frozen" in commands
    assert "A fix goes in a separate pull request" in commands
    assert "a rule the model follows, not a mechanical push block" in commands
    assert "the run log records the freeze, so `--resume` keeps it" in commands
    row = next(
        line for line in flags.splitlines() if line.startswith("| `--frozen-head`")
    )
    assert "caps the effective monitor at `1`" in row
    assert "skips the plan gate" in row
    assert "no value" in row and "`--monitor 3`" in row and "`--resume`" in row
    names = [
        line.split("|")[1].strip()
        for line in flags.splitlines()
        if line.startswith("| `--")
    ]
    # the new row follows `--merge-guard`, which keeps its place after the conflict cap
    assert names.index("`--frozen-head`") == names.index("`--merge-guard`") + 1


def test_the_flags_row_for_frozen_head_keeps_its_resume_monitor_and_no_value_tokens():
    """Issue 1388: the row still names `--resume`, `--monitor 3` and `no value` (it now says the freeze
    survives `--resume`)."""
    flags = (GUIDES / "flags.md").read_text(encoding="utf-8")
    row = next(
        line for line in flags.splitlines() if line.startswith("| `--frozen-head`")
    )
    assert "no value" in row and "`--monitor 3`" in row and "`--resume`" in row


# --- resume row 4 branches on the held cycle's push kind (review finding) ----------


def test_resume_row_4_sends_a_ci_cycle_to_the_ci_wait_and_not_to_the_re_trigger():
    """A crashed CI-fix cycle must not post review re-trigger comments: Wave 8 forbids it
    and crash recovery routes a landed `ci` push to the Wave 8 CI wait."""
    from superclaude.pr_submit.conflicts import crash_resume_plan
    from superclaude.pr_submit.models import MonitorState

    row = next(
        line
        for line in _command_section_free_resume().splitlines()
        if line.startswith("| 4 |")
    )
    row = " ".join(row.split())
    assert "branch on the dangling push record's own kind" in row
    assert "not on the held cycle id prefix" in row
    assert "A `fix` cycle runs the S5a logic of `refs/review-retrigger.md`" in row
    assert "A `ci` cycle posts no re-trigger, reply or resolve" in row
    assert "`wave8_ci_wait` plan of `crash_resume_plan`" in row
    sha = "a" * 40
    ci = {
        "kind": "ci",
        "cycle_id": "ci-1",
        "target_sha": sha,
        "review_terminal": "clean",
        "expect_checks": True,
    }
    plan = crash_resume_plan(ci, "landed", MonitorState.S5A_RETRIGGER_REVIEW)
    assert plan.directive == "wave8_ci_wait"
    fix = crash_resume_plan(
        {"kind": "fix", "cycle_id": "fix-1", "target_sha": sha},
        "landed",
        MonitorState.S5A_RETRIGGER_REVIEW,
    )
    assert fix.directive == "fsm" and fix.state == MonitorState.S5A_RETRIGGER_REVIEW


def _command_section_free_resume() -> str:
    text = _text()
    start = text.index("## 7. Resume")
    return text[start : text.index("## 8. Probe table")]


def test_resume_row_3_states_the_allowance_for_earlier_failed_mutations():
    row = next(
        line for line in _text().splitlines() if line.startswith("| 3 | `RECONCILE` |")
    )
    row = " ".join(row.split())
    assert "plus up to one more for each earlier failed mutation" in row
    assert "the transition count is the run's (plus the same allowance)" in row


def test_the_engage_table_names_the_rebind_action_and_the_fold_wording():
    from superclaude.pr_submit import merge_guard as guard_module

    engage = _section("Engage")
    assert "| `REBIND` |" in engage and "`cycle_rebound`" in engage
    assert "the held guard follows the new cycle" in engage
    assert guard_module.GuardAction.REBIND.name == "REBIND"
    resume_lines = _command_section_free_resume().splitlines()
    row = " ".join(
        next(
            line for line in resume_lines if line.startswith("| 3 | `RECONCILE` |")
        ).split()
    )
    assert "no later settle of the same cycle and direction has resolved" in row
    assert "`changed: false` means it landed" in row
    assert "cannot be told from the request itself" in row


# --- the whole-run sections (found by the design of issue 1047) ---------------------


def test_the_resume_table_has_the_post_ready_rows_and_the_created_draft_reason():
    resume = _command_section_free_resume().splitlines()
    rows = {
        line.split("|")[1].strip(): " ".join(line.split())
        for line in resume
        if line.startswith("| ")
    }
    assert list(rows)[1:] == ["1", "2", "3", "3a", "3b", "4", "5", "6", "7", "8", "9"]
    assert "`POST_READY_WINDOW` | Reason `finalized_resume`" in rows["3a"]
    assert "It makes zero ready calls" in rows["3a"]
    assert "persisted watermark and deadline" in rows["3a"]
    assert "`POST_READY_WINDOW` | Reason `redraft_resume`" in rows["3b"]
    assert "zero ready calls" in rows["3b"]
    assert "created_draft_confirmed" in rows["3"]
    assert "re-run `final_release_decision` on fresh evidence" in rows["7"]
    assert mg.GuardAction.POST_READY_WINDOW.name == "POST_READY_WINDOW"


def _probe_rows() -> dict[str, list[str]]:
    section = _text().split("## 8. Probe table")[1]
    rows = {}
    for line in section.splitlines():
        if (
            line.startswith("| ")
            and not line.startswith("| Stream")
            and "---" not in line
        ):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            rows[cells[0]] = cells[1:]
    return rows


def test_the_probe_table_records_the_observed_values_of_the_2026_12_14_probe():
    rows = _probe_rows()
    assert list(rows) == [
        "Augment",
        "Codex code review",
        "Codex security review",
        "CI on this repository",
    ]
    # draft_trigger, ready_starts_review: issue 1047 probe (throwaway PR) and a second draft PR,
    # 2026-12-14. Augment stays unknown: the two draft PRs gave opposite readings.
    observed = {
        "Augment": ["unknown", "unknown"],
        "Codex code review": ["yes", "no"],
        "Codex security review": ["yes", "no"],
        "CI on this repository": ["yes", "no"],
    }
    for stream, cells in observed.items():
        assert rows[stream][:2] == cells, stream
    assert "Vendor note (documentation, not observed here)" in _section("Probe table")
    assert (
        "`@codex security review` is a comment trigger"
        in rows["Codex security review"][-1]
    )
    # issue 1047: the security review is answered by the completed marker of the head
    assert rows["Codex security review"][2].startswith(
        "`security_review`: `answered` from the completed `codex-security-review:v1` marker"
    )
    assert "the completion signal is unknown" not in rows["Codex security review"][-1]
    observed_bullet = _section("Probe table").split("- Codex security review:")[1]
    observed_bullet = observed_bullet.split("- CI:")[0]
    assert "through `codex_security_review` on a fresh poll" in observed_bullet
    assert "defining it is a code change" not in observed_bullet


def test_the_rules_for_unknown_are_stated():
    probe = _section("Probe table")
    assert "`ready_starts_review: unknown` is treated as `yes`" in probe
    assert "`draft_trigger: unknown` posts the initial trigger once" in probe
    assert "Auto-merge after a conversion to draft is unverified" in probe
    assert "a draft is a workflow barrier, not a universal lock" in probe


def test_the_limits_state_the_ci_fix_bound_result_and_name_no_artifact_path():
    report = _section("Exit report")
    assert "no compare-and-set" in report
    assert "same-direction toggle" in report
    assert "Concurrent guard writers on one PR are unsupported" in report
    assert "`--merge-guard off` is its supported path" in report
    sentence = next(s for s in re.split(r"(?<=\.)\s", report) if "CI-fix loop" in s)
    assert "unverified" in sentence
    assert "artifacts" not in report and "ci-fix-bound" not in report


def test_the_ownership_and_ready_requests_carry_their_new_fields():
    events = _section("The five steps")
    for field in ("`purpose`", "`expected_head`", "`watermark`", "`deadline`"):
        assert field in events, field
    assert "the D-RETRY retry included" in events
    assert "`purpose` `final`" in events
    assert "`draft:a1`" in events and "`draft:a2`" in events
    for field in ("`error_class`", "`detail`", "`head_matches`", "--expect-head"):
        assert field in events or field in _text(), field


def test_the_evidence_table_covers_every_final_evidence_field():
    final = _subsection("Final release")
    for field in (
        "reviews_unanswered",
        "rereview_pending",
        "threads_blocking",
        "threads_unanswered",
        "pushes_unconfirmed",
        "security_review",
        "ci_green_sha",
        "ci_vacuous",
        "final_head_reviewed",
        "unverified_medium_plus_count",
    ):
        assert f"`{field}`" in final, field
        assert field in mg.FinalEvidence.__dataclass_fields__, field
    assert "Disclosure only" in final


# --- the old per-cycle contract is gone, and the skill never merges --------------

SRC_ROOT = REPO_ROOT / "src" / "superclaude"
CONTRACT_FILES = (
    SKILL_DIR / "SKILL.md",
    SKILL_DIR / "refs" / "merge-guard.md",
    SKILL_DIR / "refs" / "review-retrigger.md",
    SKILL_DIR / "refs" / "loop-guard.md",
    SKILL_DIR / "refs" / "state-machine.md",
    SKILL_DIR / "refs" / "thread-reply.md",
    SRC_ROOT / "commands" / "pr-submit.md",
    REPO_ROOT / "docs" / "user-guide" / "commands.md",
    REPO_ROOT / "docs" / "user-guide" / "flags.md",
)
# Phrases of the per-fix-cycle contract. The wording of a hand-wrapped line is not part
# of the contract, so the text is lower-cased and its whitespace collapsed first.
STALE_PHRASES = (
    "once per fix cycle",
    "once per cycle id",
    "while a fix cycle runs",
    "medium-or-higher routed-finding trigger",
    "finding of medium severity or higher is routed to a fix",
    "finding of medium severity or higher to a fix",
    "verified medium-or-higher review finding is routed",
)


def _flat(text: str) -> str:
    return " ".join(text.lower().split())


def test_no_primitive_or_doc_keeps_the_per_cycle_guard_contract():
    stale = []
    sources = {str(path): path.read_text(encoding="utf-8") for path in CONTRACT_FILES}
    sources["merge_guard.py docstring"] = mg.__doc__ or ""
    for name, text in sources.items():
        flat = _flat(text)
        stale += [(name, p) for p in STALE_PHRASES if p in flat]
    assert not stale, stale


def test_the_skill_never_merges_or_enables_auto_merge():
    # tests/skills/test_worker_contract.py is the backstop that pins the whole file set;
    # this test names the three forbidden literals under the skill folder.
    forbidden = ("gh pr merge", "--auto", "--admin")
    hits = []
    for path in sorted(SKILL_DIR.rglob("*")):
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        hits += [(str(path), word) for word in forbidden if word in text]
    assert not hits, hits


# --- The exit report names a merge only on a verified read (issue 1593) -----------

MERGE_SEEN_LINE = "merge_seen: pr=<N> repo=<REPO> state=MERGED observed=<UTC time>"
NOT_OPEN_ROW = "| `terminal_halted` | `pr_not_open` |"


def test_the_exit_table_splits_the_not_open_row_into_merged_and_closed_or_unreadable():
    text = _text()
    assert "| PR closed or merged |" not in text
    rows = [line for line in text.splitlines() if NOT_OPEN_ROW in line]
    assert len(rows) == 2, rows
    assert rows[0].startswith("| PR merged (a read of this run passes `merged_read`) |")
    assert rows[1].startswith(
        "| PR closed without a merge, or its live state unreadable |"
    )


def test_the_output_table_has_one_merge_seen_row_right_after_merge_guard_live():
    lines = _skill().splitlines()
    rows = [n for n, line in enumerate(lines) if line.startswith("| `merge_seen` |")]
    assert len(rows) == 1, rows
    live = [n for n, ln in enumerate(lines) if ln.startswith("| `merge_guard_live` |")]
    assert rows == [live[0] + 1]
    assert MERGE_SEEN_LINE in lines[rows[0]]


def test_the_exit_report_names_the_merge_line_and_neither_waits_nor_cleans_up():
    report = _section("Exit report")
    assert f"`{MERGE_SEEN_LINE}`" in report
    assert "only when a read of this run passes `merged_read`" in report
    assert "the exit's live read, or an earlier read of the same run" in report
    assert "a failed read never prints it" in report
    assert "never waits for a merge after its existing windows" in report
    assert "never runs `/sc:closeout` or `/sc:worktrees`" in report
    assert (
        "the first successful merged read is remembered for the exit report" in report
    )
    assert "a resume assumes nothing survived" in report


def test_the_output_row_and_the_ref_say_the_same_about_an_earlier_merged_read():
    # Greptile review of pull request 1606: the row and the ref must not disagree on whether
    # a merge seen earlier in the run is reported when the exit's own read fails.
    row = next(
        line for line in _skill().splitlines() if line.startswith("| `merge_seen` |")
    )
    for text in (row, " ".join(_section("Exit report").split())):
        assert "only when a read of this run passes `merged_read`" in text
        assert "an earlier read of the same run" in text
    assert "a later failed exit read does not erase" in row
    assert (
        "a later failed live read is reported apart and does not erase it"
        in " ".join(_section("Exit report").split())
    )
    assert "the exit's live read is a successful read" not in row


def test_the_ref_writes_the_state_words_merged_and_closed_without_backticks():
    # test_every_action_name_in_the_tables_is_a_guard_action treats a backticked
    # upper-case word as an action name, so a PR state word is written plain.
    assert not re.search(r"`(MERGED|CLOSED)`", _text())


@pytest.mark.parametrize(
    "path",
    [SKILL, *sorted((SKILL_DIR / "refs").glob("*.md"))],
    ids=lambda path: path.name,
)
def test_every_line_naming_closeout_or_worktrees_says_never(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if "/sc:closeout" in line or "/sc:worktrees" in line:
            assert "never" in line, (path.name, line)
