"""Text contracts for the four review skills (issue 1780)."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src/superclaude"


def read(rel: str) -> str:
    return (SRC / rel).read_text(encoding="utf-8")


def flat(text: str) -> str:
    return " ".join(text.split())


ADVERSARIAL = "skills/sc-adversarial-protocol/SKILL.md"


# --- Task 1: the two medium adversarial contradictions -----------------------


def test_unresolved_conflicts_is_never_typed_as_a_list():
    for rel in (
        ADVERSARIAL,
        "skills/sc-brainstorm-protocol/SKILL.md",
        "skills/sc-brainstorm-protocol/refs/handoff-routing.md",
    ):
        text = read(rel)
        assert not re.search(r"unresolved_conflicts`?:\s*\[?<?list", text), rel
        assert not re.search(r"unresolved_conflicts:\s*\n\s*type: \W*list", text), rel


def test_pipeline_bans_only_compare_and_agents_and_stops_on_a_missing_input():
    skill, command = read(ADVERSARIAL), read("commands/adversarial.md")
    assert "Cannot use --pipeline with --compare or --agents." in skill
    assert "Mutually exclusive with `--compare` and `--agents`" in command
    for text in (skill, command):
        assert "--compare/--source" not in text
        assert "--source/--generate/--agents. Pipeline" not in text
    assert "New run: --source or --generate is missing" in skill
    assert "the source is unreadable" in skill
    assert "a missing or unreadable input stops the run" in command
    assert (
        "a resume takes both from its manifest; a manifest that lacks them needs both flags"
        in command
    )
    assert "New run or resume: the source is unreadable" in skill
    assert "so it needs neither flag" in flat(skill)
    assert (
        "A manifest written without them, with a generate phase, needs both flags"
        in flat(skill)
    )


def test_pipeline_generate_phases_and_resume_say_where_the_source_comes_from():
    skill = flat(read(ADVERSARIAL))
    assert "A phase with no dependency reads --source." in skill
    assert (
        "joined in depends_on order into <pipeline_output>/<phase_id>/source.md"
        in skill
    )
    assert (
        "A resume takes the source path and the generate type from the manifest"
        in skill
    )
    assert "A changed source (SHA-256 differs from source_sha256) re-runs" in skill


# --- Task 2: low adversarial findings ----------------------------------------


def test_adversarial_low_findings():
    skill = read(ADVERSARIAL)
    lists = re.findall(r'"One of: (state_variables[a-z_, ]*)"', skill)
    assert len(lists) == 2 and lists[0] == lists[1]
    assert "<pipeline_output>/<phase_id>/adversarial/variant-*.md" in skill
    assert 'base_path / "adversarial" / "variant-*.md"' in skill
    assert "A model name in the artifact's own content is not rewritten" in skill
    assert "Placeholder — variant generation" not in skill
    assert "sc_roadmap_v2" not in skill and "generic_integration" in skill


# --- Task 3: auggie review comment rules, inputs and resume ------------------

AUGGIE = "skills/sc-auggie-review-protocol/"


def test_inline_comment_rule_is_the_same_in_skill_and_rubric():
    skill, rubric = read(AUGGIE + "SKILL.md"), read(AUGGIE + "refs/severity-rubric.md")
    assert (
        "Inline comments for each Critical and High finding (in `--depth deep` mode also for Medium)"
        in skill
    )
    assert (
        "High findings receive inline `gh` comments at every depth; Medium findings only in `--depth deep` mode."
        in rubric
    )


def test_every_gh_call_with_a_target_names_the_repository():
    # the frontmatter lists permission patterns, not calls
    skill = read(AUGGIE + "SKILL.md").split("\n---\n", 1)[1]
    # a call is `gh pr <verb> <N|<PR>...` or `gh api repos/...`; prose mentions have no target
    calls = re.findall(r"gh (?:pr \w+ (?:<N>|<PR>)|api repos/)[^`\n]*", skill)
    assert len(calls) >= 4
    for call in calls:
        assert (
            "--repo <owner>/<repo>" in call or "gh api repos/<owner>/<repo>/" in call
        ), call


def test_wave_one_names_both_input_files():
    skill = read(AUGGIE + "SKILL.md")
    step2 = skill[
        skill.index("2. Collect the **changed-file list**") : skill.index(
            "3. For snapshot mode"
        )
    ]
    step4 = skill[
        skill.index("4. Save `<output-dir>/inputs/metadata.json`") : skill.index(
            "5. **Size.**"
        )
    ]
    assert "`<output-dir>/inputs/files.txt`" in step2
    assert "`HEAD`" in step4


def test_handoff_resume_is_marked_skill_only():
    ref = read(AUGGIE + "refs/remediation-handoff.md")
    assert (
        "The `--resume` flag exists only in this skill, not in the command file." in ref
    )
    assert "remediation_status" not in ref


# --- Task 4: reflect escalation warnings and the write boundary --------------

REFLECT = "skills/sc-reflect-protocol/"


def test_first_tier_stops_warn_and_name_the_missed_limit():
    skill = read(REFLECT + "SKILL.md")
    row2 = next(ln for ln in skill.splitlines() if ln.startswith("| 2 | `C ≥ 0.85`"))
    row8 = next(ln for ln in skill.splitlines() if ln.startswith("| 8 | Default |"))
    for row in (row2, row8):
        assert (
            "STOP at T1" in row and "WARN if `coverage_pct < <coverage-floor>`" in row
        )
    assert (
        "file count (`S_scope`)" in row8 and "unmapped share (`S_dev_density`)" in row8
    )
    rubric = read(REFLECT + "refs/reflection-rubric.md")
    assert "exits the T1 STOP path" not in rubric
    assert "default row may still stop at T1" in rubric


def test_sole_writer_sentences_carry_the_exceptions():
    skill = read(REFLECT + "SKILL.md")
    listing = next(
        ln
        for ln in skill.splitlines()
        if ln.startswith("**Writes outside the output folder.**")
    )
    for name in (
        "docs/memory/reflect/deviation-patterns-{slug}.md",
        ".superclaude/",
        ".dev/evidence/",
        "--report-dir",
        ".dev/reflect/runs.jsonl",
        "/tmp/sc-reflect-audit-<pid>.log",
        ".dev/tasks/to-do/",
        "VERIFICATION_ARTIFACT_EXCLUDES",
        "snapshot checkout",
    ):
        assert name in listing, name
    for old in (
        "read-only outside `<output>/`) + 1",
        "only filesystem write reflect performs",
        "the SOLE mutation phase outside <output>/",
        "only** wave that mutates repository state",
        "never mutate outside `<output>/` regardless",
    ):
        assert old not in skill, old
    claims = [
        ln
        for ln in skill.splitlines()
        if re.search(
            r"SOLE wave|SOLE phase|SOLE wave|ONLY step|\*\*only\*\* wave|only step that moves|0-6, all read-only|Waves 0-6 (?:are|never)",
            ln,
        )
    ]
    assert len(claims) >= 6
    for line in claims:
        assert "exceptions" in line, line


# --- Task 5: promotion contradictions ----------------------------------------


def _values(line: str) -> set[str]:
    return {v for v in re.findall(r"[a-z_-]+", line) if v != "null"}


def _contract_list(key: str) -> set[str]:
    skill = read(REFLECT + "SKILL.md")
    line = re.search(rf"^{key}: ([^#\n]+)", skill, re.M)[1]
    return _values(line)


def _ref_line(start: str) -> str:
    ref = read(REFLECT + "refs/promotion-adapters.md")
    return next(ln for ln in ref.splitlines() if ln.startswith(start))


def test_promotion_ref_uses_only_contract_values():
    actions = set(
        re.findall(r"`([a-z-]+)`", _ref_line("- `promotion_action`:").split(":", 1)[1])
    )
    assert actions and actions <= _contract_list("promotion_action")
    ref = read(REFLECT + "refs/promotion-adapters.md")
    assert "verify-failed" not in ref
    everywhere = set(re.findall(r"promotion_action: `?([a-z-]+)", ref))
    assert everywhere and everywhere <= _contract_list("promotion_action"), everywhere
    skips = set(re.findall(r"skip_reason: ([a-z-]+)", ref))
    skips |= set(
        re.findall(r"`([a-z-]+)`", _ref_line("- `skip_reason`:").split("skill:", 1)[1])
    )
    assert skips and skips <= _contract_list("promotion_skip_reason")
    fails = set(
        re.findall(
            r"`([a-z_]+)`", _ref_line("- `promotion_fail_reason`").split("):")[-1]
        )
    )
    assert fails == _contract_list("promotion_fail_reason")
    assert "reject_reason" not in ref and "free-form" not in _ref_line(
        "- `skip_reason`:"
    )
    assert "no promotion-log entry" not in ref


def test_neither_file_says_nothing_is_ever_rolled_back():
    for rel in ("SKILL.md", "refs/promotion-adapters.md"):
        text = read(REFLECT + rel)
        assert "never auto-rolls-back" not in text, rel
        assert "attempts the inverse move on its own" in text, rel


def test_promotion_log_statements_about_the_rollback_command():
    skill, ref = (
        read(REFLECT + "SKILL.md"),
        read(REFLECT + "refs/promotion-adapters.md"),
    )
    assert "present whenever something was moved, failed included" in skill
    assert '<source>"   # only on action=moved' not in skill
    assert "where something was moved" in skill and "where something was moved" in ref
    assert (
        "cp -a <destination> <source>" in skill
        and "cp -a <destination> <source>" in ref
    )
    assert "the promotion-log entry follows the rollback rule above" in ref
    assert "removed on mv_error/source_disappeared" in skill
    assert (
        "sha_mismatch records whether the inverse move succeeded and omits it when it did"
        in skill
    )
    assert "step 7.6 removes `rollback_command` from the pre-written entry" in ref
    assert "A `rejected` entry is written with no `rollback_command`" in ref
    assert (
        "A `sha_mismatch` entry records whether the automatic inverse move succeeded, and omits the command when it did."
        in ref
    )
    assert "no `rollback_command` is emitted because no mutation occurred" not in ref


def test_return_contract_statements_about_the_rollback_command():
    skill, ref = (
        read(REFLECT + "SKILL.md"),
        read(REFLECT + "refs/promotion-adapters.md"),
    )
    assert "# only set on promotion_action: moved or resumed" in skill
    assert (
        "the return contract (`promotion_rollback_command`) sets the command only on `moved` or `resumed`"
        in ref
    )


# --- Task 6: reflect low findings (numbers, fallbacks, names) ----------------


def test_reflect_counts_and_budget_rows_agree():
    skill = read(REFLECT + "SKILL.md")
    for text in (skill, read(REFLECT + "refs/input-resolution.md")):
        assert "all other 8 conditions still apply" in text
        assert "all other 7" not in text
    assert "`6 ≤ N < 65`" in skill and "`N ≥ 65`" in skill
    assert "N < 52" not in skill and "N=52" not in skill


def test_reflect_fallback_f1_is_defined_once():
    skill = read(REFLECT + "SKILL.md")
    assert skill.count("- **F1**:") == 1
    assert "F1: retry once with reduced depth" not in skill
    assert skill.count("F1 (§4.5 step 5.0)") == 2


def test_reflect_cites_names_not_line_numbers():
    skill = read(REFLECT + "SKILL.md")
    assert not re.search(r"(SKILL|evidence-validator)\.md:\d", skill)
    assert not re.search(r"Makefile:\d", read(REFLECT + "refs/ops-integration.md"))
    assert "L1213" not in read(REFLECT + "refs/promotion-adapters.md")


def test_reflect_gate_uses_the_contract_field_name():
    skill = read(REFLECT + "SKILL.md")
    for start in (
        "9. **`",
        "- For the promotion gate:",
        "| **Wave 7 promotion adapters",
    ):
        line = next(x for x in skill.splitlines() if x.startswith(start))
        assert "adversarial_convergence_score" in line, start
        assert not re.search(r"(?<![\w.])convergence_score", line), start
    assert "condition 9 on `adversarial_convergence_score`" in read(
        REFLECT + "refs/promotion-adapters.md"
    )


def test_reflect_boundary_and_testability_rows():
    skill = read(REFLECT + "SKILL.md")
    assert "STOP with explicit install instruction" not in skill
    assert "reachability_real_boot_ran == true" not in skill


def test_reflect_refs_match_the_skill_on_citations_and_reachability():
    assert not re.search(r"§4 line \d", read(REFLECT + "refs/coverage-mapping.md"))
    grader = read(REFLECT + "refs/grader-extensions.md")
    assert "reachability_real_boot_ran == true" not in grader
    assert "Real-boot-only Regression" not in grader


# --- Task 7: reflect refs and maintainer text --------------------------------


def _reflect_files():
    root = SRC / REFLECT
    return {
        p.name: p.read_text(encoding="utf-8") for p in root.rglob("*") if p.is_file()
    }


def test_reflect_names_no_missing_flag_or_cost_generator():
    for name, text in _reflect_files().items():
        for gone in ("--remediate-docs", "--resume-from", "--recursive", "--strategy"):
            assert gone not in text, (name, gone)
        assert not re.search(
            r"(?i)regenerate[^\n]*(sync-cost-profile|cost.profile)", text
        ), name
        assert not re.search(
            r"(?i)sync-cost-profile[^\n]*regenerate|regenerated via `make", text
        ), name
    skill = read(REFLECT + "SKILL.md")
    assert "Run reflection on its own intermediate output" in skill
    mark = "`--no-escalate`, `--executor-model` and `--t2-engine` are skill-only flags"
    line = next(x for x in skill.splitlines() if x.startswith("- `--t2-engine legacy"))
    assert mark in line


def test_reflect_input_flag_count_matches_its_list():
    ref = read(REFLECT + "refs/input-resolution.md")
    listing = ref.split("## Flag enumeration")[1].split("\n## ")[0]
    flags = re.findall(r"(?m)^- `(--[a-z0-9-]+)", listing)
    assert f"This reference lists {len(flags)} flags;" in listing
    assert {"--t2-engine", "--no-verify", "--no-reachability"} <= set(flags)
    assert "Required for UC-2; recommended for UC-1" not in listing


def test_reflect_rubric_classes_tie_rule_and_build_pointers():
    rubric = read(REFLECT + "refs/reflection-rubric.md")
    assert "{Authorized expansion, Necessary deviation, Drift, Regression}" in rubric
    assert "Open Question" not in rubric
    for text in (rubric, read(REFLECT + "SKILL.md")):
        assert "is the capability order" in text
    for name, text in _reflect_files().items():
        if name.endswith(".md"):
            assert "merged-requirements" not in text, name


def test_reflect_has_no_build_request_pointers_and_states_the_quick_target():
    for name, text in _reflect_files().items():
        assert "BUILD_REQUEST" not in text, name
        assert not re.search(r"spec §(4\.0|7\)|10\.6|15\.1)", text), name
    ops = read(REFLECT + "refs/ops-integration.md")
    skill = read(REFLECT + "SKILL.md")
    for text in (ops, skill):
        assert "empty" in text and "so it checks nothing" in text
        assert "full eval set" not in text
    assert "3 pilot cases, <30s" not in ops


def test_reflect_refs_claim_no_cost_generator_or_old_draft_text():
    for name, text in _reflect_files().items():
        assert "regenerator" not in text, name
        assert "brainstorm spec also references" not in text, name


def test_reflect_necessary_deviation_gets_no_remediation_task():
    ref = read(REFLECT + "refs/remediation-handoff.md")
    row = next(x for x in ref.splitlines() if x.startswith("| §10.2 Necessary"))
    assert row.count("No remediation task") == 2 and "venue" not in row


# --- Task 8: troubleshoot self-review stop and flag list ---------------------

TROUBLESHOOT = "skills/sc-troubleshoot-protocol/"


def test_self_review_blocker_has_one_stop_at_wave_5():
    skill = read(TROUBLESHOOT + "SKILL.md")
    assert "do not proceed to Wave 5" not in skill
    assert skill.count("no remediation is offered") == 1
    row = next(
        x for x in skill.splitlines() if x.startswith("| `self-review` flags blocker")
    )
    assert (
        "STOP at Wave 5 with `partial` status" in row and "no remediation offer" in row
    )


def test_troubleshoot_wave_0_lists_every_command_flag():
    skill = read(TROUBLESHOOT + "SKILL.md")
    line = next(x for x in skill.splitlines() if x.startswith("1. Parse flags."))
    hint = next(
        x
        for x in read("commands/troubleshoot.md").splitlines()
        if x.startswith("argument-hint:")
    )
    wanted = set(re.findall(r"--[a-z-]+", hint))
    wanted |= {"--no-doc-discovery", "--unattended", "--report-dir"}
    assert wanted <= set(re.findall(r"--[a-z-]+", line)), wanted
    marked = line.split("skill-only flags")[1]
    assert (
        "--no-diagnosability-audit" in marked
        and "--reset-diagnosability-rounds" in marked
    )


# --- Task 9: the three handoff copies share their steps ----------------------

HANDOFFS = tuple(
    f"skills/sc-{name}-protocol/refs/remediation-handoff.md"
    for name in ("reflect", "troubleshoot", "auggie-review")
)

# One row per shared step: (name, reflect, troubleshoot, auggie-review). Each entry
# is text found on exactly one line of that copy ("^" means the line starts with
# it), so deleting that line is always noticed. None: the copy has no such step.
SHARED_STEPS = (
    (
        "offer only after a finished review",
        "Loaded by Wave 6 only when",
        "Loaded only when `--fix` is set",
        "The review completed successfully",
    ),
    (
        "no offer without its flag",
        "| no `--remediate`",
        "Without `--fix`, no route runs.",
        "`--remediation-offer` is true",
    ),
    (
        "the offer is shown word for word",
        "presents this verbatim",
        "surfaces this prompt verbatim",
        "emits this message verbatim",
    ),
    (
        "the offer names building the plan",
        "1. Build a phased tasklist package",
        "1. Build a phased tasklist package",
        "Phase B — /sc:workflow on the spec",
    ),
    (
        "the offer names the pre-review result",
        "2. Show workflow's built-in pre-review result",
        "2. Show you the pre-review result",
        "Phase C — review the pre-review",
    ),
    (
        "the offer names the run command",
        "3. Stop and show the literal",
        "3. Stop and surface the literal",
        "/sc:implement <pkg>/<id>.md)",
    ),
    (
        "the offer names the final check",
        "4. After you run it and report back",
        "4. After you run /sc:implement and report back",
        "Phase E — /sc:reflect --mode post",
    ),
    (
        "only a yes builds",
        "`yes` proceeds; anything else",
        "| `yes` (or affirmative variant",
        "Reply 'yes' to proceed with Phase A",
    ),
    (
        "a no ends the chain",
        "If no: the report at",
        "| `no` (or any non-affirmative)",
        "If they say no, that's the final answer",
    ),
    (
        "an unattended run shows no offer",
        "headless rule is selected whatever",
        "`--unattended` this offer is never shown",
        "`--unattended` the offer never fires",
    ),
    (
        "write the workflow source first",
        "2. Write `<output-dir>/remediation-source.md`",
        "1. Write `<output-dir>/remediation-source.md`",
        "First build the workflow source",
    ),
    (
        "the source has references",
        "^   ## References",
        "^   ## References",
        "plus a `## References` section",
    ),
    (
        "review notes go into the source",
        "remediation-review-notes.md, flattened",
        "remediation-review-notes.md, flattened",
        "a `## Review Feedback` section",
    ),
    (
        "flatten list syntax",
        "**Flatten list syntax.**",
        "**Flatten rule.**",
        "Flatten list syntax in the copy",
    ),
    (
        "workflow flags",
        "--depth standard --handoff none",
        "--depth standard --handoff none",
        "--depth standard --handoff none",
    ),
    (
        "never hand off to implement",
        "Never pass `--handoff implement`: that",
        "**Never** pass `--handoff implement`",
        "(never `--handoff implement`",
    ),
    (
        "never pass the retired output flag",
        "Do not pass `--output` (retired",
        "Never pass `--output` — it is retired",
        "Never pass `--output` (retired)",
    ),
    (
        "resolve the plan from the contract",
        "resolve the absolute tasklist path",
        "resolve the absolute tasklist path",
        "resolve the absolute tasklist path",
    ),
    (
        "no automatic retry",
        "Any other status (for example",
        "Any other status → surface it",
        "surface the STOP code and do not retry",
    ),
    (
        "follow superseded packages",
        "names a `superseded_by` package",
        "names a `superseded_by` package",
        "names a `superseded_by` package",
    ),
    (
        "never emit an archived plan",
        "Never emit an archived plan",
        "Never emit an archived plan",
        "Never emit an archived plan",
    ),
    (
        "never emit a failed plan",
        "a plan whose contract says `review_verdict: FAIL`",
        "a plan whose contract says `review_verdict: FAIL`",
        "a plan whose contract says `review_verdict: FAIL`",
    ),
    (
        "surface the plan path",
        "surface both with the tasklist path",
        "surface the path and the literal command",
        "Surface the tasklist path with a one-line summary",
    ),
    (
        "no second pre-review",
        "does **not** make a separate call",
        "Do not call `/sc:reflect --mode pre` again",
        "Never call `/sc:reflect --mode pre` a second time",
    ),
    (
        "show the pre-review result",
        "surface both with the tasklist path",
        "- Surface `reflect_status` and",
        "Surface `reflect_status` and `reflect_report_path`",
    ),
    (
        "fallback review",
        "fall back to spawning the `self-review`",
        "fall back to a native review",
        "fall back to the `self-review` agent",
    ),
    (
        "no findings: go on to the next phase",
        "no findings → proceed to Phase C",
        "`success` with no blocking findings",
        "**no significant concerns**",
    ),
    (
        "findings lead to a refactor question",
        "[refactor / proceed]",
        "- Findings → ask",
        "If it reports **concerns**",
    ),
    (
        "review notes are appended",
        "append it to `<output-dir>/remediation-review-notes.md`",
        "append the recommendation to",
        "append the concerns to",
    ),
    (
        "a refactor builds a new package",
        "re-run Phase A as above",
        "re-run Phase A — this creates",
        "re-run Phase B — this creates",
    ),
    (
        "the tasklist is never edited",
        "Reflect itself never edits the tasklist.",
        "The tasklist is never edited from findings",
        "the tasklist is never edited from findings",
    ),
    (
        "record the starting commit",
        "Record `baseline_ref",
        "Record `baseline_ref",
        "record `baseline_ref",
    ),
    (
        "show the run command",
        "^  /sc:implement <abs-path>",
        "^  /sc:implement <pkg>/<id>.md",
        "^  Run: /sc:implement",
    ),
    (
        "the user runs the plan",
        "the skill never runs `/sc:implement`",
        "The skill **never** auto-executes",
        "The skill **does not auto-execute**",
    ),
    (
        "stop after the command",
        "The skill stops here.",
        "The skill stops here.",
        "The skill will wait.",
    ),
    (
        "show the post-run command",
        "^  /sc:reflect --mode post --spec",
        "^  /sc:reflect --mode post --spec",
        "Phase E — /sc:reflect --mode post",
    ),
    (
        "check only when the user returns",
        "Only fires if the user comes back",
        "Only fires if the user comes back",
        "After the user signals execution is complete",
    ),
    (
        "run the post-run check with log and commit",
        "^  /sc:reflect --mode post --spec",
        "^/sc:reflect --mode post --spec",
        "The skill invokes `/sc:reflect --mode post",
    ),
    (
        "find the archived package",
        "use whichever of to-do/done",
        "resolve by id",
        "resolve by id",
    ),
    (
        "a pass lets the user commit",
        "`OK` → emit",
        '"Safe to commit" requires the post-run review to pass',
        "recommend the user commit",
    ),
    (
        "failures are not auto-fixed",
        "do not auto-fix",
        "do not auto-fix",
        "surface the issues and ask the user",
    ),
    (
        "a blocker stops before execution",
        "A blocker → STOP",
        "Blocker in the report → STOP",
        None,
    ),
    (
        "workflow unavailable",
        "`sc:workflow-protocol` unavailable",
        "`sc:workflow-protocol` unavailable",
        None,
    ),
)


def _lines_with(text, marker):
    lines = text.split("\n")
    if marker.startswith("^"):
        return [i for i, x in enumerate(lines) if x.startswith(marker[1:])]
    return [i for i, x in enumerate(lines) if marker in x]


def _wrong_steps(column, text):
    return [
        row[0]
        for row in SHARED_STEPS
        if row[column] is not None and len(_lines_with(text, row[column])) != 1
    ]


def test_every_handoff_copy_has_every_shared_step():
    for column, rel in enumerate(HANDOFFS, 1):
        assert _wrong_steps(column, read(rel)) == [], rel


def test_removing_a_shared_step_line_is_noticed():
    for column, rel in enumerate(HANDOFFS, 1):
        lines = read(rel).split("\n")
        for row in SHARED_STEPS:
            if row[column] is None:
                continue
            (hit,) = _lines_with("\n".join(lines), row[column])
            kept = "\n".join(lines[:hit] + lines[hit + 1 :])
            assert row[0] in _wrong_steps(column, kept), (rel, row[0])


def test_troubleshoot_handoff_matches_its_skill():
    ref = read("skills/sc-troubleshoot-protocol/refs/remediation-handoff.md")
    phase_a = ref.split("### Phase A")[1].split("### Phase B")[0]
    assert phase_a.index("sc:impact-protocol") < phase_a.index("1. Write")
    assert "four-token" not in ref
    assert "not_applicable>" not in ref


def test_an_archived_or_failed_plan_stops_the_chain():
    for rel in HANDOFFS[1:]:
        line = next(
            x for x in read(rel).splitlines() if "Never emit an archived plan" in x
        )
        assert (
            "no tasklist path, no next phase and no `/sc:implement` command" in line
        ), rel
    assert "treat it as a blocker here" in read(HANDOFFS[0])


# --- Task 13: the two dead package markers ----------------------------------


def test_review_skill_folders_hold_no_package_marker():
    for name in ("sc-adversarial-protocol", "sc-reflect-protocol"):
        assert not (SRC / "skills" / name / "__init__.py").exists(), name


# --- Task 14: the auggie evaluation file is not shipped ---------------------


def test_auggie_review_skill_ships_no_evals_folder():
    assert not (SRC / "skills/sc-auggie-review-protocol/evals").exists()


# --- Task 15: the tracked troubleshoot fixtures are not ignored -------------


def test_troubleshoot_fixtures_are_not_ignored_and_other_logs_are():
    def ignored(path: str) -> bool:
        cmd = ["git", "check-ignore", "-q", "--no-index", path]
        return subprocess.run(cmd, cwd=ROOT, check=False).returncode == 0

    base = "tests/troubleshoot/fixtures/"
    for rel in (
        "procedures/verdict-source/conclusion-only.log",
        "procedures/verdict-source/marker.log",
        "procedures/verdict-source/no-marker.log",
        "regression/sysbox-20260918/MANIFEST",
    ):
        assert not ignored(base + rel), rel
    assert ignored("tests/elsewhere/run.log")


def test_a_resumed_manifest_source_path_is_confined():
    skill = flat(read(ADVERSARIAL))
    assert (
        "The manifest is untrusted for the path: before reading it, resolve the "
        "manifest's source path (follow symlinks). Read it only when the resolved "
        "file is one git tracks in the current checkout, or this run's --source "
        "resolves to the same file; otherwise STOP: 'Pipeline manifest source is "
        "not a tracked file, pass --source to confirm: <path>'."
    ) in skill
    assert "is read only when `--source` names the same file" in read(
        "commands/adversarial.md"
    )
