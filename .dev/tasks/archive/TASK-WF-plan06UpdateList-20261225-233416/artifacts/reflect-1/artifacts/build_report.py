"""Write REPORT.md.draft for this review run from the merged findings (text below) and the coverage table.

Usage: build_report.py <citations_revalidated> <citations_dropped>
The findings block and the prose "Evidence" lines come from one list, so they cannot disagree.
"""

import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
ID = "TASK-WF-plan06UpdateList-20261225-233416"
PKG = ".dev/tasks/to-do/" + ID
PLAN = PKG + "/" + ID + ".md"
SRC = PKG + "/source.md"
MAIN = "src/superclaude/cli/main.py"
DOCTOR = "src/superclaude/cli/doctor.py"
SKILL = "src/superclaude/cli/install_skill.py"
SKILLS = "src/superclaude/cli/install_skills.py"
CG = "src/superclaude/cli/install_codegraph.py"
INIT = "src/superclaude/cli/__init__.py"
T_UPDATE = "tests/cli/test_update_command.py"
T_DOCTOR = "tests/unit/test_cli_doctor.py"
T_BRANCH = "tests/cli/test_coordinator_standing_branch.py"

FIX_B1 = ('In the first acceptance criterion of Task 2 replace `-k "update or install_skill or wire"` with '
          '`-k "not test_list_reads_commands_from_the_target_folder and not '
          'test_importing_the_command_line_leaves_the_import_path_alone"`.')
FIX_B2 = ('In Task 4, in the bullet on `_check_skills_installed`, after "sorted and joined with `, `." insert: '
          '"The same line is also returned under a `warnings` key, added only when a file could not be read, so '
          '`superclaude doctor` prints it without `--verbose` (`src/superclaude/cli/main.py:540-548`) and the other '
          'results keep their exact shape."')
FIX_B3 = ('In Task 1, replace the whole bullet on `test_skill_check_names_an_unreadable_command_file` with: '
          '"- `test_skill_check_names_an_unreadable_command_file`, parametrized over two cases: two files `bad.md` and '
          '`worse.md` in the commands folder whose bytes are not UTF-8 (`b"\\xff\\xfe\\x00"`), and two files of the same '
          'names that are symbolic links to a path that does not exist. Each case calls '
          '`_check_skills_installed(skills_dir=..., commands_dir=...)` three times, adding to the same folders: first '
          'with only the two unreadable files and no skill; then after installing the skill `sc-other` with '
          '`_write_skill` (`:26-32`); then after adding the command `recommend` with `_write_command` (`:18-24`), which '
          'needs the skill `sc-recommend`, which is not installed. Every call returns without raising, has `passed` '
          '`False`, has in `details` the line `Could not read command file(s): ` followed by both full paths, sorted '
          'and joined with `, `, and has `warnings` equal to a list holding only that line; the details of the third '
          'call also hold `Missing command-required skill(s): sc-recommend`, which shows that the other files are '
          'still checked."')
FIX_M1 = ('In Task 2 replace "the failure line prints the mark once." with "the failure line prints the mark once: it '
          'adds `❌` only when the message does not already start with it, so the failures `install_skill_command` '
          'returns itself keep the mark." In Task 1, at the end of the bullet on '
          '`test_install_skill_reports_a_failing_copy`, add: "Before the replacement, a first call that installs '
          '`no-such-skill` with the same `--target` gives exit code 1 and its output holds `❌` exactly once (this call '
          'passes today and is a guard)."')
FIX_M2 = ('In Task 1 replace "`superclaude.cli.install_core.install_core_files` is replaced by a function that records '
          'its call" with "`superclaude.cli.install_core.install_core_files` is replaced by a function named '
          '`install_core_files` that records its call".')
FIX_M3 = ('Replace the Constraints line for whoever commits this work with: "- For whoever commits this work: take in '
          '`origin/integration` before each commit and never while a task is open. The Task 6 changelog entry is '
          'committed on its own, as the last commit, after taking in the newest `origin/integration`; code taken in at '
          'that point is not retested by this plan." In the Constraints line on test runs replace "The full test run '
          'happens once, before the commit," with "The full test run happens once, before the first commit,". In the '
          'Constraints line on the real home folder replace "The executor\'s full run before the commit is not changed '
          'by this." with "The executor\'s full run before the first commit is not changed by this."')
FIX_M4 = ('In Task 1 replace "and the listings are not stubbed." with "the listings are not stubbed, and `PATH` is set '
          'to an empty folder under `tmp_path` (as `test_install_list_prints_codegraph_block_read_only` does at '
          '`:494-496`) so that no real `codegraph` runs."')


def c(role, path, a, b=None, quote=None):
    d = {"role": role, "path": path, "line_start": a, "line_end": a if b is None else b}
    if quote:
        d["quote"] = quote
    return d


def p(a, b=None, quote=None):
    return c("plan", PLAN, a, b, quote)


def s(a, b=None, quote=None):
    return c("spec", SRC, a, b, quote)


F = [
    dict(id="B1", severity="MAJOR", blocking=True, category="unpassable-check", refs=[],
         title="Blocking (Decision): the test filter of Task 2 selects two tests that cannot pass before Tasks 3 and 5.",
         text="Task 2's first acceptance command runs `tests/cli/test_update_command.py` with the filter `update or install_skill or wire` and says it passes. pytest's `-k` option also matches the file name, and the file name holds the word `update`, so the filter selects every test of the file (a collect-only run on today's file: 32 of 32). Two of the tests Task 1 adds to that file stay failing after Task 2: the list test until Task 3 changes the listing, and the import-path test until Task 5 deletes the import-path line. The criterion therefore cannot be met at the end of Task 2, and Task 3 depends on Task 2. Source: reviewer-1 F1, reviewer-2 F1 and the first-pass card F1 (one defect).",
         claim="Blocking (Decision): the -k filter of Task 2's first acceptance command contains the word update, which matches the file name test_update_command.py and so selects the whole file, including test_list_reads_commands_from_the_target_folder (fixed in Task 3) and test_importing_the_command_line_leaves_the_import_path_alone (fixed in Task 5); the criterion cannot pass at the end of Task 2.",
         cites=[p(69, quote='-k "update or install_skill or wire"'), p(43, 44), p(85), p(124)]),
    dict(id="B2", severity="MAJOR", blocking=True, category="contradiction", refs=["C-0499"],
         title="Blocking (Decision): a plain `superclaude doctor` would not name the file it cannot read.",
         text="The `doctor` command prints a check's `warnings` always and its `details` only with `--verbose`. Task 4 puts the line `Could not read command file(s): ...` into the details only, and the missing-skill result of today's check has no warnings either. A person who runs `superclaude doctor` without `--verbose` would see the skills check fail and no file name. The plan's Goal, its changelog text and the source all say that doctor names the file. Source: reviewer-1 F2, and the blind re-grading of the first-pass card found the same.",
         claim="Blocking (Decision): doctor prints a check's details only with --verbose (main.py:540-548); Task 4 returns the unreadable paths in details only, so a plain superclaude doctor names no file, against plan lines 15 and 140 and source line 15.",
         cites=[p(99), p(15), p(140), s(15), c("code", MAIN, 540, 548), c("code", DOCTOR, 362, 367)]),
    dict(id="B3", severity="MAJOR", blocking=True, category="other", refs=["C-0499"],
         title="Blocking (Decision): the unreadable-file test passes for a build that does not do what Task 4 requires.",
         text="In both cases of the planned test the commands folder also holds a readable command whose skill is missing. That missing skill alone already makes today's check fail, so `passed` is `False` without the new behaviour. A build that adds the new line only on the missing-skill result passes the test and the Task 4 criterion, yet reports the check as passed when an unreadable file is the only problem. The check has three results (missing skill, skills installed, no skills), and the test never installs a skill, so it also never reaches the middle one, which is the normal state of a real installation. Task 4's text does require the failure; what is too weak is the check of it. Source: reviewer-1 F3 and reviewer-2 F2 (one defect), with four items of the debate's fault-finder in the repair (INV-001, INV-002, INV-003, INV-005).",
         claim="Blocking (Decision): both cases of test_skill_check_names_an_unreadable_command_file also hold a command with a missing skill and install no skill, so passed False holds without the new behaviour and the returns at doctor.py:369-374 and 376-380 are never reached with an unreadable file; a build that leaves the check passing for an unreadable file alone satisfies plan lines 48 and 104, against plan line 99 and source line 42.",
         cites=[p(48, quote="In both cases the folder also holds a readable command"), p(104), p(99), s(42), s(69),
                c("code", DOCTOR, 353, 354), c("code", DOCTOR, 362, 367), c("code", DOCTOR, 369, 374),
                c("code", DOCTOR, 376, 380), c("code", T_DOCTOR, 26, 32)]),
    dict(id="M1", severity="MAJOR", blocking=False, category="other", refs=[],
         title="Medium: no check covers the cross mark of the failures `install-skill` returns itself.",
         text="Task 2 says the failure line of `install-skill` prints the mark once. The one new test takes the path where the copy raises, and there the step wrapper supplies the mark. The failures `install_skill_command` returns itself (for example a skill that is not found) carry no mark, so the line in `main.py` is their only one. A build that deletes that mark passes every check of the plan and prints those failures unmarked. Source: reviewer-1 F5, with the fault-finder's item INV-004 in the repair.",
         claim="Medium: plan line 66 says the install-skill failure line prints the mark once, but the only test (plan line 42) takes the raising path where main.py:24 supplies the mark; failures returned by install_skill_command (install_skill.py:30-33) get their mark only at main.py:510, and no check covers it.",
         cites=[p(66), p(42), c("code", MAIN, 503, 511), c("code", MAIN, 24), c("code", SKILL, 30, 33)]),
    dict(id="M2", severity="MAJOR", blocking=False, category="other", refs=["C-0549"],
         title="Medium: the update test needs a name the plan does not require.",
         text="The failing-step test must find the text `install_core_files` in the output. The step wrapper builds its message from the name of the function it was given, and the test replaces `install_core_files` by its own function. The text appears only when that replacement is itself named `install_core_files`. The plan does not say so; with another name the test stays red after Task 2. Source: reviewer-1 F6 and the first-pass card F2.",
         claim="Medium: plan line 41 asserts the text install_core_files in the output; _run_step prints step.__name__ (main.py:24), so the stand-in must be named install_core_files, which the plan does not require.",
         cites=[p(41), c("code", MAIN, 18, 24)]),
    dict(id="M3", severity="MAJOR", blocking=False, category="missing-requirement", refs=["INF-035", "INF-036"],
         title="Medium: the plan speaks of one commit where the source asks for two.",
         text="The source says to take in the development branch before each commit and to write the changelog entry as the last commit, after taking in the newest development branch. The plan says to take in `origin/integration` \"before the commit\" and that the changelog entry \"is written last\", and its line on test runs also speaks of \"the commit\". Source: the blind re-grading of the first-pass card; both Round 2 advocates graded it Medium; the fault-finder's item INV-010 is in the repair.",
         claim="Medium: source lines 81-82 require a take-in of origin/integration before each commit and the changelog entry as its own last commit; plan lines 27 and 29 speak of one commit and say only that the entry is written last.",
         cites=[s(81), s(82), p(29), p(27), p(22)]),
    dict(id="M4", severity="MAJOR", blocking=False, category="contradiction", refs=[],
         title="Medium: the new list test would start the real `codegraph` program.",
         text="Task 1 says every new test uses no real program. `install --list` always runs its codegraph block, which starts a `codegraph` program found on PATH with `--version`, and the planned list test neither empties PATH nor replaces that block. On a machine that has the program, the test starts a real program. The neighbouring existing test avoids this by pointing PATH at an empty folder. Source: the first-pass card F4 (a note there), raised to Medium by both Round 2 advocates.",
         claim="Medium: the list test of plan line 43 neither empties PATH nor replaces the codegraph block of install --list, so it runs codegraph --version on a copy found on PATH (install_codegraph.py:104-115), against 'no real program' at plan line 36; the existing test at test_update_command.py:494-496 sets PATH to an empty folder.",
         cites=[p(43), p(36), c("code", CG, 104, 115), c("code", T_UPDATE, 494, 496)]),
    dict(id="N1", severity="MINOR", blocking=False, category="other", refs=["C-0548"],
         title="Note: the reason given for the coordinator branch tests is true but leaves something out.",
         text="Task 5 says that test file covers the start check, which imports the command line in a new process. The tests of the built-in start check there run a stand-in package, but other tests of the same file start new processes that load the real command line, so the criterion can fail because of this change and stays. Reviewer 1 graded this blocking with the reason that the criterion cannot fail; both Round 2 advocates found that reason false (reviewer-1 F4, lowered).",
         claim="Note: plan line 126 keeps a criterion on tests/cli/test_coordinator_standing_branch.py; its script at line 621 imports superclaude.cli.coord_standing in a new process and src/superclaude/cli/__init__.py:13 loads main.py, so the check is real; the line does not say that the tests of the built-in start check use a stand-in package.",
         cites=[p(126), c("code", T_BRANCH, 621, 623), c("code", INIT, 13)]),
    dict(id="N2", severity="MINOR", blocking=False, category="other", refs=["INF-041"],
         title="Note: the review's own requirement table omits one condition of the source.",
         text="The source says two audit statements stay open on issue 1766 until issue 1786 names them. The row of this review's requirement table holds only the sentence before it. The table is a review input; no text of the plan rests on it (reviewer-2 F3, lowered from Medium).",
         claim="Note: the review's inferred-requirement table omits the condition of source line 101 that audit statements C-1240 and C-1383 stay open on issue 1766 until issue 1786 names them.",
         cites=[s(101)]),
    dict(id="N3", severity="MINOR", blocking=False, category="other", refs=["INF-027"],
         title="Note: the full test run before the commit keeps the normal environment.",
         text="The source says every run and every test uses a temporary home. The plan starts each task's test command with a temporary home and says the executor's full run is not changed by this. That follows the written order of the coordinator, who approves the plan (one full test run in the normal environment). Nobody checked whether the repository's whole test suite writes into the real home; that is a property of the suite, not of this plan.",
         claim="Note: plan line 22 exempts the executor's full run from the temporary-home prefix, which departs from source line 76 on the coordinator's written order; whether the whole suite writes into the real home is unchecked.",
         cites=[p(22), s(76)]),
    dict(id="N4", severity="MINOR", blocking=False, category="other", refs=[],
         title="Note: the by-hand command of Task 5 is written in two pieces.",
         text="The prefix is in the Constraints section and the command in Task 5; the plan does not write the one resulting command. Both Round 2 advocates found the two lines enough to compose it (first-pass card F3).",
         claim="Note: the Task 5 by-hand command is given as the prefix of plan line 22 plus the command of plan line 120, not as one command.",
         cites=[p(22), p(120)]),
    dict(id="N5", severity="MINOR", blocking=False, category="other", refs=[],
         title="Note: three narrow gaps remain in the unreadable-file test after its repair.",
         text="After the repair of B3, a build can still pass while it catches only some kinds of operating-system error (the \"no permission\" case has no test of its own, which the plan already tells the pull request to say), while it does not sort the paths on a file system that lists them in name order, or while it adds a `warnings` key to a result where every file is readable (only the no-commands result is compared in full). Both Round 3 advocates listed them and proposed no change.",
         claim="Note: after the B3 repair a build that catches only some OSError kinds, does not sort the paths, or adds a warnings key to an all-readable result can still pass; plan line 30 already discloses the untested no-permission case and tests/unit/test_cli_doctor.py:66-70 is the only whole-result comparison.",
         cites=[p(30), p(99), c("code", T_DOCTOR, 66, 70)]),
]


def short(cite):
    name = {PLAN: "plan", SRC: "source.md"}.get(cite["path"], cite["path"])
    a, b = cite["line_start"], cite["line_end"]
    return f"{name}:{a}" if a == b else f"{name}:{a}-{b}"


def bullets(prefix, bold):
    out = []
    for f in F:
        if not f["id"].startswith(prefix):
            continue
        ev = ", ".join(short(x) for x in f["cites"])
        if bold:
            out.append(f"- **{f['id']}. {f['title']}** {f['text']}\n  - Evidence: {ev}.")
        else:
            out.append(f"- {f['id']}. {f['title']} {f['text']} Evidence: {ev}.")
    return "\n".join(out)


inferred = (OUT / "artifacts" / "inferred-requirements.md").read_text(encoding="utf-8").strip()
rows = sum(1 for line in inferred.splitlines() if line.startswith("| INF-"))
total = rows + sum(len(f["cites"]) for f in F)
revalidated, dropped = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (0, 0)
block = "\n".join(
    json.dumps({"id": f["id"], "severity": f["severity"], "blocking": f["blocking"], "category": f["category"],
                "lens": "reflect-pre", "claim": f["claim"], "refs": f["refs"], "citations": f["cites"]},
               ensure_ascii=False)
    for f in F
)
counts = {k: sum(1 for f in F if f["id"].startswith(k)) for k in "BMN"}

report = f"""# Reflect report (mode pre): plan {ID}

```yaml
contract_version: 1.9.0
status: success   # the debate converged (12 of 12 points; the two HIGH items of the fault-finder were settled in a third round) and the evidence validator ran; the verdict on the plan is FAIL
mode: pre
tier_reached: 2
confidence_calibrated: 0.80   # blind calibration of the Tier 1 card (the two reviewer cards calibrated at 0.30 and 0.92; per-finding scores are in panel/cards)
citations_total: {total}
citations_revalidated: {revalidated}
citations_dropped: {dropped}
citations_inferred: 0
citation_budget_policy: full_reread   # every citation was re-read although the total is above 20
coverage_degraded: parsed-sparse
```

Plan: `{PLAN}`
Source: `{SRC}`

## In plain words

Background: This is the review of the work plan for issue 1766, part 06 (a failed step of `superclaude update` or `install-skill` is reported instead of ending in a traceback, `install --list --target` reads the chosen folder, `doctor` names a command file it cannot read, and loading the command line no longer changes Python's import path) before any code is written. Two independent reviewers read the plan against its source text and the code, and a structured debate merged their findings.
What each answer does: No answer needed. The verdict is FAIL with three blocking findings, and the workflow repairs them on a copy of the plan and reviews the repaired plan again without asking anyone.
Risks: One blocking finding is a check the plan sets for itself that a correct build could not pass (the executor would stop at Task 2). The other two would let a build through that does not do what the plan promises: a plain `doctor` run would not name the unreadable file, and the test of that behaviour would pass for a build that names an unreadable file only when a skill is also missing and reports the check as passed when the unreadable file is the only problem. The four Medium findings are repaired afterwards in one separate pass.

## Verdict

FAIL (merged verdict, adversarial merge, 12 of 12 debated points agreed, judge: the orchestrating session). Tier 2 ran because the source has no requirement ids the parser recognises (0 parsed, {rows} inferred), which forbids a Tier 1 stop. {counts['B']} blocking findings, {counts['M']} medium findings, {counts['N']} notes.

## Coverage

- Parsed requirements: none (the source's only labels are audit statements such as C-0549, which the requirement-id pattern does not match), so `coverage_pct` is undefined for the parsed set.
- Inferred requirements: {rows}; the text matcher mapped 26 (`coverage_pct_union` 0.619). The first-pass card read the 16 unmatched rows by hand: the behaviour each one names is in Tasks 1, 2, 4, 5 and 6 or in the plan's Constraints section, except INF-032 (new tests go in new files where possible): the plan puts the tests in the two existing files that the source's own test table names and does not say why; the debate raised no finding on it. Three rows are carried only in part: the take-in before each commit (INF-035) and the changelog entry as the last commit (INF-036), both M3, and the temporary home for every run (INF-027, a matched row; N3).
- The five tests of the source (source.md:66-70) are in Task 1 (plan:41-49), with one more test for `install-skill` (plan:42). The two acceptance checks of the source (source.md:57-58) are in Task 5 (plan:119-120).
- Machine-readable merged findings of the debate: `adversarial/merged-verdict.yaml` (B1 to B3, M1 to M4, N1 to N5). Panel artifacts: `panel/`. Reviewers: sonnet (analyzer), haiku alias (qa, see Grounding notes).

## Findings (after the debate)

### Blocking

{bullets('B', True)}

### Medium (warning; repaired only in the one Medium pass)

{bullets('M', True)}

### Notes

{bullets('N', False)}

## Reviser brief

Blocking finding ids: B1, B2, B3. What each one calls for:

- **B1**: {FIX_B1}
- **B2**: {FIX_B2}
- **B3**: {FIX_B3}

Medium finding ids (for the one Medium pass, after no blocking finding is open): M1 to M4. What each one calls for:

- **M1**: {FIX_M1}
- **M2**: {FIX_M2}
- **M3**: {FIX_M3}
- **M4**: {FIX_M4}

## Inferred requirements (Pass 2)

{inferred}

## Grounding notes

- Reviewer 2 was launched on the haiku alias (pin `claude-haiku-5-5`), but its session record shows the model `gpt-6.1-sol`: identity mismatch (`identity_mismatch_suspected: true`). Reviewer 1's session record shows `claude-sonnet-5-6`, as pinned.
- The blind calibrator did not run on the opus alias: the owner's word of 2026-12-25 is "Opus 5.6 should be avoided in general with sonnet 5.6 being the go to". It ran on the sonnet alias for the first-pass card and for reviewer 2's card, and on the haiku alias for reviewer 1's card, so that no card was graded by its own class (`calibrator_diversity: degraded`).
- The debate judge ran on the same model as the plan author (`claude-fable-5-2`). The advocates, the fault-finder and the merge executor ran on the sonnet alias (the Round 3 advocate files record `claude-gw-tier1b[1m]`, the evidence validator's session record `claude-sonnet-5-6`). Executor class not resolved.
- Evidence validator: 89 citations re-read (47 in the findings block, 42 inferred-requirement rows), none dropped and none corrected. It named eight statements outside the citations that were wrong or too broad; all were corrected in this report before it was published (the risk sentence on B3, two coverage sentences, the requirement row of N3, the wording of N1 and of M4, the re-read count, and what the Round 3 advocates accepted). It also tried each repair against the code by reading: the B3 test fails on today's code and passes on a correct build only together with the B2 repair, and the guard call of M1 ends with exit code 1 and one mark on today's code.
- Rounds 2 and 3 of the debate used a fresh advocate per side, because the launch-level guard blocks follow-up messages to a helper session.
- The debate's fault-finder returned two HIGH items against the Round 2 agreement (INV-001: the test never reaches the result with skills installed; INV-002: the `warnings` entry was asserted in one call only). A third round was run for its six open items; both advocates accepted all six gaps, some only in part, and rejected the fault-finder's own fixes for INV-001 and INV-003 in favour of stronger ones; the repairs of B3, M1 and M3 carry them (`adversarial/adversarial/invariant-probe.md`). One wording choice was made by the judge: the second unreadable entry is a second file of the same kind, not a folder.
- Commands run, all read-only: collect-only runs of the plan's test filters on today's test files (whole update test file 32 tests; Task 2's filter 32 of 32; Task 3's filter 5; Task 4's filter 9), a count of the step-wrapper lines (9 today), and one check that importing the command line today adds exactly one entry to the import path. No test was executed and no installer was run. That the two tests of B1 fail at the end of Task 2 is read from the plan and the code, not observed.
- The citation pre-check flagged two of reviewer 2's citations because their files are not in the input snapshot (the collect-only output and the review's own requirement table); this report cites plan and source lines instead.
- Not verified: whether the 32 existing tests of the update test file pass today (the Task 2 check itself would show it), and whether the repository's whole test suite writes into the real home.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / {total}` = 0.00

## Recommendations

### Recommendation R-001: Repair B1, B2 and B3 on a copy of the plan and review the copy again

- **File:** {PLAN}
- **Change:** Apply the three changes of the Reviser brief for B1, B2 and B3 by the surgical route of the workflow skill.
- **Verifier:** The re-review marks B1, B2 and B3 resolved and the plan gate of the workflow skill passes on the copy.
- **Linked deviation(s):** none (pre-execution review; findings B1, B2 and B3)
- **Priority:** P0

### Recommendation R-002: Repair M1 to M4 in the one Medium pass

- **File:** the placed plan that replaces the one above
- **Change:** Apply the four changes of the Reviser brief for M1 to M4.
- **Verifier:** The final review reports no blocking finding.
- **Linked deviation(s):** none (findings M1 to M4)
- **Priority:** P1

## Findings block

```findings-v2
{block}
```
"""
(OUT / "REPORT.md.draft").write_text(report, encoding="utf-8")
print("citations_total", total, "rows", rows, counts)
