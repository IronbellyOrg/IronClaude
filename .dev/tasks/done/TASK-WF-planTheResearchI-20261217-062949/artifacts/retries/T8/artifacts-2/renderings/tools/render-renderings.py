"""Fill the incumbent template and the three variants from the three fact sheets (issue 961, Task 8).

Each rendering uses only facts that are in that sample's fact sheet. Prompt comments are replaced by their filled
content, a checklist line is ticked only when the fact sheet supports it, and a fact the sheet lacks is not invented.
"""
import hashlib
import re

ROOT = "/home/coder/workspaces/worktrees/IronClaude/issue-961"
PKG = f"{ROOT}/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949"
ART = f"{PKG}/artifacts"
OUT = f"{ART}/renderings"
COMMIT = "acc38359bd2cfb771bddab09a445ef3c9061fb70"


def marker_text(path):
    txt = open(path, encoding="utf-8").read()
    marker = "<!-- TEMPLATE TEXT BEGINS BELOW THIS LINE -->\n"
    assert txt.count(marker) == 1
    return txt.split(marker, 1)[1]


def sha12(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:12]


TEMPLATES = {
    "incumbent": open("/tmp/reflect-961/incumbent.md", encoding="utf-8").read(),
    "variant-a": marker_text(f"{ART}/variants/variant-a-minimal.md"),
    "variant-b": marker_text(f"{ART}/variants/variant-b-size-aware.md"),
    "variant-c": marker_text(f"{ART}/variants/variant-c-reviewer-first.md"),
}
VERSION = {
    "incumbent": f"the incumbent template at repository commit {COMMIT}",
    "variant-a": f"./artifacts/variants/variant-a-minimal.md, file sha256 starting {sha12(f'{ART}/variants/variant-a-minimal.md')}",
    "variant-b": f"./artifacts/variants/variant-b-size-aware.md, file sha256 starting {sha12(f'{ART}/variants/variant-b-size-aware.md')}",
    "variant-c": f"./artifacts/variants/variant-c-reviewer-first.md, file sha256 starting {sha12(f'{ART}/variants/variant-c-reviewer-first.md')}",
}

# ---------------------------------------------------------------- sample data (facts from the fact sheets only)
S951 = dict(
    key="pr951",
    pr=951,
    lines=1504,
    header_fact="pull request 951, body fetched 2026-12-17T07:36:07Z (last updated 2026-12-10T20:06:38Z), head commit c1f57adfac0787fef6c846daa039c43cececbf9d, facts from ./artifacts/samples/pr-951-facts.md",
    one_line="Continue the 30-criterion scoring repair on integration by closing the original-candidate and readable-report agreement gaps.",
    summary=[
        "Continues the existing 30-criterion scoring repair on current integration; the 2026-12-09 continuation closes the remaining original-candidate and readable-report agreement gaps.",
        "It does not claim a successful paid or live debate or an observed model-backed reflect recovery.",
    ],
    look_first="Start with the five source files of the sc-adversarial-protocol skill (627 additions and 103 deletions), then tests/adversarial/test_scoring_contract_376.py (773 additions).",
    changes=[
        "src: five files of the sc-adversarial-protocol skill (SKILL.md, refs/artifact-templates.md, refs/debate-protocol.md, refs/scoring-protocol.md and scripts/validate_scoring.py), 627 additions and 103 deletions",
        "tests: tests/adversarial/test_scoring_contract_376.py (773 additions) and tests/unit/test_cli_install.py (1 addition)",
    ],
    areas=[
        ("src", "src/superclaude/skills/sc-adversarial-protocol/ (SKILL.md, refs/artifact-templates.md, refs/debate-protocol.md, refs/scoring-protocol.md, scripts/validate_scoring.py)", "627 additions and 103 deletions"),
        ("tests", "tests/adversarial/test_scoring_contract_376.py, tests/unit/test_cli_install.py", "774 additions"),
    ],
    closing=None,
    nonclosing=["Refs #376 (issue 376 is open; this PR does not establish whole-issue acceptance)"],
    skill="This is an explicitly authorized existing bug-fix PR. Real callers checked: reflect Tier 2 Mode A and brainstorm delegation. No unavailable ROI evaluation is claimed.",
    testing=[
        "Ran: uv run pytest over five test files with -q: 332 passed. All six current-head CI checks succeeded. Targeted Ruff, formatter, whitespace and development-sync checks passed. The installed helper ran in a temporary directory outside the checkout (helper-level evidence only).",
        "Not run: the full repository test suite and typecheck (not run in this continuation). Not run: the current-head automated review (it reached its bounded timeout with no attributable completion). Not run: the model-backed rejected-merge witness and the paid or live full acceptance debate (needs separate authorization).",
    ],
    verification=[
        ("332 targeted scoring, installation and reflect compatibility tests (uv run pytest over five test files, -q)", "ran", "VERIFIED", "332 passed"),
        ("targeted Ruff, formatter, whitespace and development-sync checks", "ran", "INFERRED", "reported as passed, no output in the fact sheet"),
        ("six current-head CI checks", "ran", "VERIFIED", "all six succeeded, including Python 3.10 and Test Summary"),
        ("installed helper in a temporary directory outside the checkout", "ran", "INFERRED", "helper-level evidence only"),
        ("full repository test suite and typecheck", "not run", "UNVERIFIED", "not run in this continuation"),
        ("current-head automated review", "not run", "UNVERIFIED", "reached its bounded timeout with no attributable completion"),
        ("model-backed rejected-merge witness and paid or live full acceptance debate", "not run", "UNVERIFIED", "needs separate paid or live authorization"),
    ],
    risk="The model-backed rejected-merge witness and the paid or live full acceptance debate were not run, so acceptance of issue 376 is not established.",
    rollout="not known: the fact sheet records no rollout or rollback statement.",
    screenshots="Not applicable: protocol and CLI changes only.",
    notes=[
        "Not known: how this body was created, by hand or by the PR-submit skill.",
        "Not known: the commit list of the pull request was not fetched.",
        "Not known: whether the body was edited after the merge beyond the update time of 5 seconds after it.",
    ],
    ticks={
        "K5": (False, "(1504 lines of difference, above the guideline of about 200)"),
        "K7": (True, "(tests/adversarial/test_scoring_contract_376.py adds 773 lines)"),
        "K8": (False, "(lint and format checks passed in targeted form; typecheck not run)"),
        "K10": (False, "Not known: the fact sheet names no LC- row."),
        "K11": (False, "Not known: the fact sheet records no read-only run against the real host."),
        "K12": (True, "(all six current-head CI checks succeeded)"),
    },
)

S1408 = dict(
    key="small",
    pr=1408,
    lines=10,
    header_fact="pull request 1408, body fetched 2026-12-17T07:36:51Z (last updated 2026-12-16T04:59:32Z), head commit 88b1146bf4aa73b6b6aa27215729cc4889e48bb2, facts from ./artifacts/samples/small-facts.md",
    one_line="Move the Ponytail pin expectations in the tests and the installation page to v5.4.0.",
    summary=[
        "Integration has been red since pull request 1407 moved the shipped Ponytail pin to v5.4.0 without updating the tests and docs that still named v5.3.3; two tests in tests/cli/test_install_user_setup.py fail on integration itself.",
        "This change updates the expected pin constants in the test file and the version text in the installation page, and keeps the v5.3.2 constants of the two upgrade tests.",
    ],
    look_first="Start with tests/cli/test_install_user_setup.py (2 additions, 2 deletions), then docs/getting-started/installation.md (3 additions, 3 deletions).",
    changes=[
        "tests/cli/test_install_user_setup.py: the expected pin constants now name v5.4.0",
        "docs/getting-started/installation.md: the version text now states v5.4.0",
        "The v5.3.2 constants of the two upgrade tests stay",
    ],
    areas=[
        ("tests", "tests/cli/test_install_user_setup.py", "the expected pin constants now name v5.4.0"),
        ("docs", "docs/getting-started/installation.md", "the version text now states v5.4.0"),
    ],
    closing=None,
    nonclosing=["Refs #1407 (the merged pull request that moved the pin)"],
    skill=None,  # keep the template line: this PR changes tests and docs only
    testing=[
        "Ran: tests/cli/test_install_user_setup.py: 68 passed. ruff check and ruff format --check clean, and make lint passes. The documented Ponytail behaviour was rechecked against upstream v5.4.0 and still holds. Both tags resolve to the commits named. make verify-sync reports drift in this fresh worktree because its gitignored copy was never populated; this change touches no synced files.",
        "Not run: nothing is marked not run in the body.",
    ],
    verification=[
        ("tests/cli/test_install_user_setup.py", "ran", "VERIFIED", "68 passed"),
        ("ruff check, ruff format --check and make lint", "ran", "VERIFIED", "clean, and make lint passes"),
        ("documented Ponytail behaviour rechecked against upstream v5.4.0", "ran", "INFERRED", "the body says it still holds; no output in the fact sheet"),
        ("both tags resolve to the commits named", "ran", "INFERRED", "stated in the body"),
        ("make verify-sync", "ran", "VERIFIED", "reports drift in the fresh worktree because its gitignored copy was never populated; the change touches no synced files"),
    ],
    risk=None,
    rollout=None,
    screenshots="Not applicable: the changed areas are one test file and one docs page.",
    notes=[
        "Not known: whether an issue tracked the red integration.",
        "Not known: how this body was created.",
        "Not known: the commit list of the pull request was not fetched.",
    ],
    ticks={
        "K5": (True, "(10 lines of difference in 2 files, all moving the pin expectations to v5.4.0)"),
        "K7": (False, "(existing test expectations are updated)"),
        "K8": (False, "(ruff check and format check clean and make lint passes; typecheck not known)"),
        "K10": (False, "Not known: the fact sheet names no LC- row."),
        "K11": (False, "Not known: the fact sheet records no read-only run against the real host."),
        "K17": (True, "(docs/getting-started/installation.md is updated)"),
    },
)

S1427 = dict(
    key="large",
    pr=1427,
    lines=4344,
    header_fact="pull request 1427, body fetched 2026-12-17T07:36:48Z (last updated 2026-12-17T03:04:14Z), head commit 8dbbdeae4e1eb6a8c0acd741c1f0dc8b14a57e47, facts from ./artifacts/samples/large-facts.md",
    one_line="Pass large values to jq through files in the release-testing scripts and fix five runbook gaps from the first live rehearsal (issue 1423).",
    summary=[
        "Fixes issue 1423, which came from the first live rehearsal of the release-testing skill and issue 1267: record.sh build and post stopped with jq: Argument list too long because 47 row issue bodies of 156408 bytes passed as one command-line argument of 131072 bytes.",
        "The row bodies, parsed results, carry decisions and waivers now reach jq through files; refusal tokens, messages and JSON shapes are unchanged. The rehearsal runbook gains fixes F1 to F5: update the package first, register the scratch clone in Orca, add the parent issue to the Project by hand, state the limit of the stub seed, and paginate the first probe.",
    ],
    look_first="Start with the three scripts of the sc-release-testing-protocol skill under src (26 additions and 9 deletions), then the three test files under tests/skills (594 additions and 1 deletion); 53 of the 61 files are plan package files under .dev/tasks.",
    changes=[
        "src: scripts/common.sh, scripts/file-tests.sh and scripts/record.sh of the sc-release-testing-protocol skill, 26 additions and 9 deletions",
        "docs: docs/testing/release/rehearsal.md and docs/testing/release/a6-baseline.md, 29 additions and 9 deletions",
        "tests: test_release_testing_file_tests.py, test_release_testing_record.py and test_release_testing_step_files.py under tests/skills, 594 additions and 1 deletion",
        ".dev: 53 plan package files under .dev/tasks (the plan package .dev/tasks/done/TASK-WF-issueBody-20261216-215139), 3676 additions",
    ],
    areas=[
        ("src", "scripts/common.sh, scripts/file-tests.sh and scripts/record.sh of the sc-release-testing-protocol skill", "26 additions and 9 deletions"),
        ("docs", "docs/testing/release/ (rehearsal.md, a6-baseline.md)", "29 additions and 9 deletions"),
        ("tests", "tests/skills/ (test_release_testing_file_tests.py, test_release_testing_record.py, test_release_testing_step_files.py)", "594 additions and 1 deletion"),
        (".dev", ".dev/tasks/ (53 plan package files)", "3676 additions"),
    ],
    closing="Closes #1423",
    nonclosing=["Refs #1267 (the parent of the rehearsal)"],
    skill="Not known: the fact sheet does not say whether editing scripts of the sc-release-testing-protocol skill counts as a skill change. None of the listed needs (linked proposal issue, before-and-after evidence, known callers, reviewer approval, CI evaluation) is claimed.",
    testing=[
        "Ran: failing-first tests for row bodies, parsed results and waivers above 131072 bytes (build and post), a proposal and a row filing; each fails on the old scripts with Argument list too long. jq wrapper tests keep each refusal reachable. A static test fails when a growing value is given to jq as --arg or --argjson again. The runbook check and its damage tests pin each added sentence. Full suite: 5 failures, one caused by this change and fixed, three that fail the same way on a clean origin/integration, and one wall-clock test that passes alone.",
        "Not run: nothing is marked not run, but the body marks one item unverified: no script adds each row to the Project.",
    ],
    verification=[
        ("failing-first tests for row bodies, parsed results and waivers above 131072 bytes, a proposal and a row filing", "ran", "INFERRED", "each fails on the old scripts with Argument list too long, per the body"),
        ("jq wrapper tests", "ran", "INFERRED", "each refusal stays reachable, per the body"),
        ("static test for a growing value given to jq as --arg or --argjson", "ran", "INFERRED", "checked with the old defects put back on a copy, per the body"),
        ("runbook check and its damage tests", "ran", "INFERRED", "pin each added sentence, per the body"),
        ("full test suite", "ran", "VERIFIED", "5 failures: one caused by this change and fixed, three fail the same way on a clean origin/integration, one wall-clock test passes alone"),
        ("that a script adds each row to the Project", "not run", "UNVERIFIED", "the body marks it unverified: no script does"),
    ],
    risk="The body lists three deviations: docs/testing/release/a6-baseline.md changed though it is not in the plan's file list; the runbook names the Tier C rows G01C to G15C and G17C; and it is unverified that a script adds each row to the Project.",
    rollout="not known: the fact sheet records no rollout or rollback statement.",
    screenshots="Not applicable: the changed areas are scripts, docs, tests and a plan package.",
    notes=[
        "Not known: the state of issue 1267, the parent of the rehearsal.",
        "Not known: how this body was created.",
        "Not known: whether the three failures that occur on a clean origin/integration still occur.",
        "Not known: the commit list of the pull request was not fetched.",
    ],
    ticks={
        "K5": (False, "(4344 lines of difference, above the guideline of about 200)"),
        "K7": (True, "(594 test lines added)"),
        "K9": (False, "(plan package .dev/tasks/done/TASK-WF-issueBody-20261216-215139 is named; whether every task QA passed is not known)"),
        "K10": (False, "Not known: the fact sheet names no LC- row."),
        "K11": (False, "Not known: the fact sheet records no read-only run against the real host."),
        "K17": (True, "(docs/testing/release/rehearsal.md is updated)"),
    },
)

SAMPLES = [S951, S1408, S1427]

CHECK_KEYS = {
    "K1": "Opened with `/sc:pr-submit",
    "K2": "For collaborators:",
    "K3": "Branch rebased onto",
    "K4": "Commit messages conform",
    "K5": "Changes are limited",
    "K6": "Follows existing code",
    "K7": "Add appropriate tests",
    "K8": "Lint/Format/Typecheck",
    "K9": "Ledger:",
    "K10": "Launch contexts:",
    "K11": "Any changed command that reads live",
    "K12": "CI/CD pipeline",
    "K13": "One approving review",
    "K14": "Secrets and authentication",
    "K15": "Necessary files excluded",
    "K16": "No breaking changes",
    "K17": "Update documentation",
    "K18": "Add comments to complex",
    "K19": "Properly document API",
}


def once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


def fill_checklist(text, s):
    out = []
    seen = set()
    for line in text.split("\n"):
        if line.startswith("- [ ] "):
            body = line[6:]
            for k, prefix in CHECK_KEYS.items():
                if body.startswith(prefix):
                    seen.add(k)
                    tick, note = s["ticks"].get(k, (False, ""))
                    line = ("- [x] " if tick else "- [ ] ") + body + (" " + note if note else "")
                    break
        out.append(line)
    assert seen == set(CHECK_KEYS), set(CHECK_KEYS) - seen
    return "\n".join(out)


def issues_block(s, both_lines):
    lines = []
    if s["closing"]:
        lines.append(s["closing"])
    lines.extend(s["nonclosing"])
    return "\n".join(lines) + "\n"


def bullets(items):
    return "\n".join("- " + i for i in items) + "\n"


def skill_fill(text, s):
    if s["skill"] is None:
        return text
    return once(text, "Not applicable: this PR does not change a skill, command or agent.\n", s["skill"] + "\n")


def table(headers, rows):
    out = "| " + " | ".join(headers) + " |\n|" + "---|" * len(headers) + "\n"
    for r in rows:
        out += "| " + " | ".join(r) + " |\n"
    return out


def render_incumbent(s):
    t = TEMPLATES["incumbent"]
    t = once(t, "<!-- Briefly explain the purpose of this PR -->\n", "\n".join(s["summary"]) + "\n")
    t = once(t, "<!-- List the major changes -->\n-\n", bullets(s["changes"]))
    t = once(t, "<!-- Include related issue numbers, if any -->\nCloses #\n", issues_block(s, False))
    t = skill_fill(t, s)
    t = once(t, "<!-- How to verify this PR works -->\n", "\n\n".join(s["testing"]) + "\n")
    t = once(t, "<!-- Attach screenshots if there are UI changes -->\n", s["screenshots"] + "\n")
    t = once(t, "<!-- What you want to communicate to reviewers, background to technical decisions, etc. -->\n", "\n\n".join(s["notes"]) + "\n")
    return fill_checklist(t, s)


REL_A = "<!-- Include related issue numbers, if any: Closes #N only when this PR finishes the issue, Refs #N when work remains -->\nCloses #\nRefs #\n"
TEST_A = '<!-- What ran, what did not run and why: write "not run" with the reason, never leave it blank -->\n'
SUM_A = "<!-- One sentence on what this PR changes and why, then what a reviewer should look at first -->\n"


def render_a(s):
    t = TEMPLATES["variant-a"]
    t = once(t, SUM_A, s["one_line"] + "\n\nLook at first: " + s["look_first"] + "\n")
    t = once(t, "<!-- List the major changes -->\n-\n", bullets(s["changes"]))
    t = once(t, REL_A, issues_block(s, True))
    t = skill_fill(t, s)
    t = once(t, TEST_A, "\n\n".join(s["testing"]) + "\n")
    t = once(t, "<!-- Attach screenshots if there are UI changes -->\n", s["screenshots"] + "\n")
    t = once(t, "<!-- What you want to communicate to reviewers, background to technical decisions, etc. -->\n", "\n\n".join(s["notes"]) + "\n")
    return fill_checklist(t, s)


def verification_rows(s, with_label):
    rows = []
    for check, result, label, ev in s["verification"]:
        rows.append((check, result, label, ev) if with_label else (check, result, ev))
    return rows


def render_b(s):
    t = TEMPLATES["variant-b"]
    small = s["lines"] < 180
    # size path
    size_start = t.index("## Size path\n")
    size_end = t.index("## Summary\n")
    path_note = f"{s['lines']} lines of difference (additions plus deletions): "
    if small:
        boxes = (f"- [x] Small path (fewer than 180 lines of difference): fill Summary, Changes, Related Issues, Testing Methods and the Checklist. Applied here: {path_note}small path.\n"
                 "- [ ] Expanded path (180 lines or more): fill the same sections and also the four sections under Expanded path only.\n")
    else:
        boxes = ("- [ ] Small path (fewer than 180 lines of difference): fill Summary, Changes, Related Issues, Testing Methods and the Checklist.\n"
                 f"- [x] Expanded path (180 lines or more): fill the same sections and also the four sections under Expanded path only. Applied here: {path_note}expanded path.\n")
    t = t[:size_start] + "## Size path\n\n" + boxes + "\n" + t[size_end:]
    t = once(t, SUM_A, s["one_line"] + "\n\nLook at first: " + s["look_first"] + "\n")
    t = once(t, "<!-- List the major changes -->\n-\n", bullets(s["changes"]))
    # related issues + expanded block
    exp_start = t.index("## Expanded path only\n")
    exp_end = t.index("## Skill, command or agent changes (not available yet)\n")
    if small:
        expanded = ""
    else:
        expanded = (
            "## Expanded path only\n\n### Change map by area\n\n"
            + table(["Area", "Files or directories", "What changed"], s["areas"])
            + "\n### Risk\n\n" + (s["risk"] or "not known: the fact sheet records no risk statement.") + "\n\n"
            + "### Rollout or rollback\n\n" + (s["rollout"] or "not known: the fact sheet records no rollout or rollback statement.") + "\n\n"
            + "### Verification matrix\n\n"
            + table(["Check", "Result", "Evidence or reason"], verification_rows(s, False))
            + "\n"
        )
    t = t[:exp_start] + expanded + t[exp_end:]
    t = once(t, REL_A, issues_block(s, True))
    t = skill_fill(t, s)
    t = once(t, TEST_A, "\n\n".join(s["testing"]) + "\n")
    t = once(t, "<!-- Attach screenshots if there are UI changes -->\n", s["screenshots"] + "\n")
    t = once(t, "<!-- What you want to communicate to reviewers, background to technical decisions, etc. -->\n", "\n\n".join(s["notes"]) + "\n")
    return fill_checklist(t, s)


def render_c(s):
    t = TEMPLATES["variant-c"]
    t = once(t, "<!-- What this PR changes and why, in one line -->\n", s["one_line"] + "\n")
    t = once(t, "<!-- The file or area a reviewer should open first, and why -->\n", s["look_first"] + "\n")
    t = once(
        t,
        "<!-- One row per area, meaning the first folder of a path, with the files or directories touched -->\n| Area | Files or directories | What changed |\n|---|---|---|\n| | | |\n",
        table(["Area", "Files or directories", "What changed"], s["areas"]),
    )
    ver_old = [l for l in t.split("\n") if l.startswith("<!-- One row per check. Result is `ran`")][0] + "\n| Check | Result | Label | Evidence or reason |\n|---|---|---|---|\n| | | | |\n"
    t = once(t, ver_old, table(["Check", "Result", "Label", "Evidence or reason"], verification_rows(s, True)))
    t = once(t, REL_A, issues_block(s, True))
    t = once(t, "<!-- List the major changes -->\n-\n", bullets(s["changes"]))
    t = skill_fill(t, s)
    t = once(t, "<!-- Attach screenshots if there are UI changes -->\n", s["screenshots"] + "\n")
    t = once(t, "<!-- What you want to communicate to reviewers, background to technical decisions, etc. -->\n", "\n\n".join(s["notes"]) + "\n")
    return fill_checklist(t, s)


RENDER = {"incumbent": render_incumbent, "variant-a": render_a, "variant-b": render_b, "variant-c": render_c}


def main():
    import os
    os.makedirs(OUT, exist_ok=True)
    for s in SAMPLES:
        for v, fn in RENDER.items():
            body = fn(s)
            extra = ""
            if v == "variant-b":
                extra = "; path applied: " + ("small" if s["lines"] < 180 else "expanded") + f" ({s['lines']} lines of difference)"
            header = f"Rendering of sample {s['key']} ({s['header_fact']}) with variant {v} ({VERSION[v]}){extra}.\n"
            with open(f"{OUT}/{s['key']}-{v}.md", "w", encoding="utf-8") as fh:
                fh.write(header + "\n---\n\n" + body)
            print(f"{s['key']}-{v}.md", len(body.splitlines()), "lines")


if __name__ == "__main__":
    main()
