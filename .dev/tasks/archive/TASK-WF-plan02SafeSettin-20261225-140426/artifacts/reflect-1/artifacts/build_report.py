"""Write REPORT.md.draft for this review run from the merged verdict's findings (text below) and the coverage table.

Usage: build_report.py <citations_revalidated> <citations_dropped>
The findings block and the prose "Evidence" lines come from one list, so they cannot disagree.
"""

import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
PKG = ".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426"
PLAN = PKG + "/TASK-WF-plan02SafeSettin-20261225-140426.md"
SRC = PKG + "/source.md"
HOOKS = "src/superclaude/cli/install_hooks.py"
KEEP = "src/superclaude/cli/install_keep.py"
SETUP = "src/superclaude/cli/install_user_setup.py"
THOOKS = "tests/cli/test_install_hooks.py"
REF = "docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md"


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
    dict(id="B1", severity="MAJOR", blocking=True, category="unpassable-check", refs=["INF-040"],
         title="Blocking (Decision): acceptance check 3 reports stale compiled files after a correct change.",
         text="The plan requires `grep -rn \"_backup_path\" src/ tests/` to print nothing, in Task 2 and again in Task 6. Run in this checkout, the command today prints five lines of the form `grep: <file>.pyc: binary file matches` for compiled files under `__pycache__` (on standard error, exit code 0), besides the seven source lines the plan removes. The shell's `grep` is `/usr/bin/grep`, with no wrapper that skips binary files. Before the Task 2 check the plan runs only pytest, and pytest writes its own compiled files, so the plain compiled files of `install_hooks` and `install_user_setup` still hold the old name after a correct change: the check gives a wrong answer for correct work. At Task 6 it probably passes, because `make verify-sync` in Task 3 imports the package and rewrites those files (inferred, not run). With `-I` the command prints the seven source lines only (run). The source states the same command, so the repair is a deliberate one-option change to the source's check. Source: reviewer-1 F1 (blocking upheld; the Round 1 advocate lowered it on a wrong belief about the shell and the Round 2 advocates both restored it).",
         claim="Blocking (Decision): the acceptance check grep -rn \"_backup_path\" src/ tests/ must print nothing, but GNU grep reports stale compiled files under __pycache__ that still hold the name after a correct Task 2, so the check gives a wrong answer for correct work; -I fixes it.",
         cites=[p(88, quote='`grep -rn "_backup_path" src/ tests/` prints nothing.'), p(169), p(165), p(87), s(148)]),
    dict(id="M1", severity="MAJOR", blocking=False, category="missing-requirement", refs=["INF-027"],
         title="Medium: no test covers a linked hook script whose file cannot be saved first.",
         text="The source's rule table says that for a live link whose file cannot be saved first nothing is written and the script is reported as failed. Task 6 states that behaviour, and the code shape makes it safe (the save runs inside the `try` whose `except` records the failure, and the save helper raises before it returns), but the two linked-hook tests cover only a successful save and a dangling link. A build that catches the save error and overwrites the user's file anyway would pass every check. The source's own list of sixteen tests holds no test for this row, so the plan follows its source here; that is why it is not blocking. Source: reviewer-1 F4 and reviewer-2 F2 (one defect; reviewer-2's blocking flag was withdrawn by its own advocate).",
         claim="Medium: no test or acceptance check covers the source rule that a live linked hook script whose file cannot be saved first is not written and is reported as failed; a build that catches the save error and overwrites anyway would pass.",
         cites=[s(94), p(62, 63), p(158), p(168), c("code", HOOKS, 292, 297), c("code", KEEP, 42, 52)]),
    dict(id="M2", severity="MAJOR", blocking=False, category="missing-requirement", refs=[],
         title="Medium: the plan drops the source's rule on the order of work.",
         text="The source says this work may not run in parallel with deliverables 3, 10 and 11 of issue 1766, because they share files, and that this work goes first. The plan's line on shared work names issues 1773 and 1775 only. The rule binds whoever schedules the other deliverables and changes nothing this plan builds or tests, so it is not blocking. Source: reviewer-2 F1 (downgraded; its advocate withdrew the blocking flag).",
         claim="Medium: the plan omits the source's rule that this work goes before deliverables 3, 10 and 11 and never runs alongside them; it binds scheduling, not this plan's tasks.",
         cites=[s(198, 202), p(24)]),
    dict(id="M3", severity="MAJOR", blocking=False, category="missing-requirement", refs=["INF-059"],
         title="Medium: the plan narrows the source's ban on running the installer commands by hand.",
         text="The source says `superclaude install`, `update` and `doctor` are never run by hand on this machine. The plan copies the first sentence of that source line and drops the second; elsewhere it bans `install` outright but `update` and `doctor --fix` only against the real home folder. No task runs either command (the by-hand check calls Python functions), so following the plan stays inside the source's limits. Source: the one plan point inside reviewer-2 F3, raised by both advocates.",
         claim="Medium: source line 175 bans running superclaude install, update and doctor by hand on this machine; the plan bans update and doctor --fix only against the real home and drops that sentence.",
         cites=[s(175), p(21, 22), p(170)]),
    dict(id="M4", severity="MAJOR", blocking=False, category="contradiction", refs=[],
         title="Medium: the plan's statement about an existing permission test is false.",
         text="Task 2 says `test_case_6_permission_denied` \"now fails at the backup\". Its fixture creates only `home/.claude`, the test makes that folder read-only, and creating the `hooks` folder fails first with \"Could not create hooks dir\". The test keeps passing and never reaches the changed code; nothing rests on the sentence. Source: reviewer-1 F2.",
         claim="Medium: the plan says test_case_6_permission_denied now fails at the backup; it fails earlier, when the hooks folder cannot be created, and never reaches the changed code.",
         cites=[p(84), c("code", THOOKS, 143, 148), c("code", THOOKS, 465, 482), c("code", HOOKS, 195, 198)]),
    dict(id="M5", severity="MAJOR", blocking=False, category="other", refs=[],
         title="Medium: the list of unedited places that still say hook scripts get no copy is far from complete.",
         text="The pull-request line of the plan names two unedited places that state the general rule \"hook scripts get no copy\". Sixteen more exist: the root README, the routing guide and its two copies, the install guide, the architecture page, the onboarding page and nine lines of one technical reference. The list is the content of a statement the pull request makes. No required deliverable rests on it, and the stale text errs on the safe side (six of the lines tell the user to copy a changed hook script first; the other ten only say there is no saved copy). Source: reviewer-1 F3, enlarged by both Round 2 advocates.",
         claim="Medium: plan line 30 names 2 unedited places that say hook scripts get no copy; 16 more exist, so the pull request statement would be incomplete.",
         cites=[p(30), c("code", "README.md", 68), c("code", "docs/user-guide/how-we-work.md", 3),
                c("code", "src/superclaude/core/HOW-WE-WORK.md", 3),
                c("code", "plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md", 3),
                c("code", "docs/getting-started/installation.md", 746),
                c("code", "docs/developer-guide/technical-architecture.md", 114),
                c("code", "docs/onboarding/ironclaude-onboarding.html", 510)]
               + [c("code", REF, n) for n in (368, 1282, 1335, 1624, 1667, 1883, 1884, 1887, 1890)]),
    dict(id="M6", severity="MAJOR", blocking=False, category="unpassable-check", refs=["INF-045"],
         title="Medium: a copy wrapper with no filter lets one failing-first test pass for the wrong reason.",
         text="Two tests wrap `shutil.copy2` \"as seen by the writer\". `shutil` is one module, so the wrapper also catches the hook-script copy loop, which runs before the settings step. In the hook-step case of `test_failed_backup_copy_leaves_no_partial_backup`, a wrapper that raises on every call fails every script, so the result is `False` whatever the settings step does: a build that reports the settings step as successful after a failed backup would pass. Source: the debate's fault-finder (INV-001).",
         claim="Medium: the copy2 wrapper of the failed-backup test is not limited to the settings file; in the hook-step case it also fails the hook-script copies, so the result is False whatever the settings step reports.",
         cites=[p(51, 52), c("code", HOOKS, 200, 205), c("code", HOOKS, 223, 227), c("code", HOOKS, 251)]),
    dict(id="M7", severity="MAJOR", blocking=False, category="contradiction", refs=[],
         title="Medium: the fixture the plan tells the tests to copy replaces four source locators, not three.",
         text="Task 1 builds its stand-in for the shipped hooks \"with the three source locators\" replaced. The fixture it cites replaces four. With the fourth left out, the hook step would read the real package's seed file and copy it into the temporary home, against the plan's own rule that no test reads or writes outside `tmp_path`. Source: the debate's fault-finder (INV-009).",
         claim="Medium: plan line 41 says three source locators are replaced; the cited fixture replaces four (_get_hooks_source, _get_hooks_scripts_source, _get_legacy_scripts_source, _get_hooks_source_root).",
         cites=[p(41), c("code", THOOKS, 123, 138), p(66), c("code", HOOKS, 235, 238)]),
    dict(id="M8", severity="MAJOR", blocking=False, category="other", refs=["INF-005", "INF-046"],
         title="Medium: two stated failure behaviours have no test.",
         text="The source's cleanup rule covers all three settings writers, but the test for a taken backup name runs the hook step and the defaults step only, not the retention script. Task 3's words give the right behaviour there (the name held by a dangling link is picked, the create fails, nothing is deleted), so this is a missing check, not a wrong instruction. Task 2 also gives `configure_playwright_browser` a new warning result when the settings backup or write fails, and no test reaches it. The debate treated the retention case as an optional test and not as a finding, and did not discuss the browser-step warning; the judge keeps both as one Medium finding because the source's cleanup rule names all three writers and Task 2 adds a result no test reaches. Source: the first-pass card (F1) and its blind calibration.",
         claim="Medium: the taken-backup-name test does not run the retention script although the source's cleanup rule covers all three writers, and no test reaches the new warning result of configure_playwright_browser.",
         cites=[p(53), p(96), s(41), s(161), p(79), c("code", SETUP, 634, 636)]),
    dict(id="N1", severity="MINOR", blocking=False, category="other", refs=[],
         title="Note: the review's own coverage table leaves out some source clauses.",
         text="The 66-row table of this review omits clauses such as the accepted limits, the scope exclusions and the kept backup messages. The table is a review input, not part of the plan, and the plan already covers these clauses except the one raised as M3 (reviewer-2 F3).",
         claim="Note: the review's coverage table omits source clauses (accepted limits, scope exclusions); it is a review input, and the plan covers them except the ban raised as M3.",
         cites=[s(8), s(208, 212), p(25)]),
    dict(id="N2", severity="MINOR", blocking=False, category="other", refs=["INF-058"],
         title="Note: the by-hand run sets only the home folder.",
         text="The source says every run sets the other path overrides too; the by-hand check sets `HOME` and explicit paths. No effect on the three functions it calls (the fault-finder, INV-013).",
         claim="Note: the by-hand check sets HOME and explicit paths but not CLAUDE_CONFIG_DIR; no effect on the three functions it calls.",
         cites=[s(174), p(170), p(40)]),
    dict(id="N3", severity="MINOR", blocking=False, category="other", refs=[],
         title="Note: the upgrade guide's clean-up commands do not list the hooks folder.",
         text="After Task 6 a saved copy of a linked hook script can appear in the hooks folder; the guide's commands that list and delete saved copies do not search there, and Task 7 does not add it. The source asks only for one line of that guide (first-pass card F2).",
         claim="Note: after Task 6 a saved copy can appear in the hooks folder, which the upgrade guide's clean-up commands do not list; the source asks only for line 69.",
         cites=[p(181, 182), c("code", "docs/getting-started/upgrading.md", 476, 479), s(118)]),
    dict(id="N4", severity="MINOR", blocking=False, category="other", refs=["INF-048"],
         title="Note: one failing-first test depends on the machine's umask.",
         text="`test_new_settings_file_is_private` fails on today's code only when the run's umask lets others read; under umask 077 it passes today. Task 1 does not say the test sets the umask (first-pass card F3).",
         claim="Note: test_new_settings_file_is_private fails on today's code only under a permissive umask; Task 1 does not set it.",
         cites=[s(163), p(55), p(67)]),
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
                "lens": "reflect-pre", "claim": f["claim"], "refs": f["refs"], "citations": f["cites"]})
    for f in F
)
counts = {k: sum(1 for f in F if f["id"].startswith(k)) for k in "BMN"}

report = f"""# Reflect report (mode pre): plan TASK-WF-plan02SafeSettin-20261225-140426

```yaml
contract_version: 1.9.0
status: success   # the debate converged (8 of 8 points, no HIGH invariant item open) and the evidence validator ran; the verdict on the plan is FAIL
mode: pre
tier_reached: 2
confidence_calibrated: 0.82   # blind calibration of the Tier 1 card (per-finding calibrated scores of the two reviewer cards are in panel/cards)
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

Background: This is the review of the work plan for sub-issue 1800 (rewrite `settings.json` and copy hook scripts without losing or exposing a user's files) before any code is written. Two independent reviewers read the plan against its source text and the code, and a structured debate merged their findings.
What each answer does: No answer needed. The verdict is FAIL with one blocking finding, and the workflow repairs it on a copy of the plan and reviews the repaired plan again without asking anyone.
Risks: The repair changes one of the source's own acceptance checks by one option (`-I`, which skips compiled files); the source's command has the same fault. If the repair were skipped, a correct change could be reported as failing its check at Task 2. The eight Medium findings are repaired afterwards in one separate pass; two of them add tests.

## Verdict

FAIL (merged verdict, adversarial merge, 8 of 8 debated points agreed, judge: the orchestrating session). Tier 2 ran because the source has no labelled requirement ids (0 parsed, {rows} inferred), which forbids a Tier 1 stop. {counts['B']} blocking finding, {counts['M']} medium findings, {counts['N']} notes.

## Coverage

- Parsed requirements: none (the source labels none), so `coverage_pct` is undefined for the parsed set.
- Inferred requirements: {rows}; the text matcher mapped 55 (`coverage_pct_union` 0.8333). The first-pass card read the 11 unmatched rows by hand: three are stated in Tasks 3, 5 and 8 and eight in the plan's Constraints section; of those, the row for source line 175 is only partly carried (M3).
- All sixteen tests of the source (source.md:156-171) and its three acceptance checks (source.md:133-148) are in the plan (plan:48-63, plan:168-170).
- Machine-readable merged findings of the debate: `adversarial/merged-verdict.yaml` (the 7 findings of the two reviewer cards and 3 follow-ups of the fault-finder: B1, M1 to M7, N1 and N2 here). M8, N3 and N4 are not in that file: they come from the first-pass card and were added by the judge. Panel artifacts: `panel/`. Reviewers: sonnet (analyzer), haiku alias (qa, see Grounding notes).

## Findings (after the debate)

### Blocking

{bullets('B', True)}

### Medium (warning; repaired only in the one Medium pass)

{bullets('M', True)}

### Notes

{bullets('N', False)}

## Reviser brief

Blocking finding ids: B1. What it calls for:

- **B1**: at the two places where the plan states the search check (the acceptance criteria of Task 2 and of Task 6), replace the command with `grep -rnI "_backup_path" src/ tests/` and say at the first one that `-I` skips compiled files and that this is the source's check 3 with that one option added, because the source's command also reports stale compiled files under `__pycache__`. In Task 6, where the plan says "Then run the source's acceptance checks", say that they are run as restated in the acceptance criteria below. In Task 2, say that no new name in `src/` or `tests/` contains the text `_backup_path`.

Medium finding ids (for the one Medium pass, after no blocking finding is open): M1 to M8. What each one calls for:

- **M1**: add a seventeenth test to Task 1, `test_linked_hook_script_whose_save_fails_is_not_written`: `hooks/freshness-pre-edit.sh` is a live link to a file under `tmp_path` whose content differs from the shipped one and whose mode is 644; `shutil.copy2` as seen by `superclaude.cli.install_keep` is wrapped: when the source argument is the link path it records the call and raises `OSError("disk full")`, every other call goes to the real function; then `install_hooks(<tmp settings path>, force=True)`. It asserts: the wrapper raised exactly once; the linked file's bytes are unchanged; its mode is still 644; the link is still a link to the same path; the result is `False`; the message contains `freshness-pre-edit.sh: disk full`; `hooks/freshness-post-read.sh` is installed with the shipped content. Make the count of tests (sixteen, in two places of Task 1) and the test names in Task 6's first acceptance criterion agree with it.
- **M2**: add one Constraints line: this work goes before deliverables 3 (pinned default plugin and browser install), 10 (remove unused code) and 11 (one copy loop) of issue 1766 and never runs alongside them, because they share files.
- **M3**: add to the Constraints line on what no test uses: `superclaude install`, `update` and `doctor` are never run by hand on this machine.
- **M4**: in Task 2's "Dependents that must keep working", say that `test_case_6_permission_denied` keeps passing but does not reach the backup: its read-only folder makes creating the hooks folder fail first (`install_hooks.py:195-198`), with a message that contains "could not".
- **M5**: in the Constraints line for whoever opens the pull request, replace the two-item list of unedited places with the full list: `README.md:68`; `docs/reference/troubleshooting.md:163`; `docs/user-guide/flags.md:358`; `docs/user-guide/how-we-work.md:3`; `docs/getting-started/installation.md:746`; `docs/developer-guide/technical-architecture.md:114`; `docs/onboarding/ironclaude-onboarding.html:510`; `{REF}:368, 1282, 1335, 1624, 1667, 1883, 1884, 1887, 1890`; `src/superclaude/core/HOW-WE-WORK.md:3`; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:3`. None of them is edited.
- **M6**: in the two Task 1 tests that wrap `shutil.copy2`, say that the wrapper acts only when the source argument of the copy is the settings file and passes every other call to the real function.
- **M7**: in Task 1's rule on the stand-in for the shipped hooks, say four source locators and name them: `_get_hooks_source`, `_get_hooks_scripts_source`, `_get_legacy_scripts_source`, `_get_hooks_source_root`.
- **M8**: add the retention script as a third case of `test_occupied_backup_name_is_reported` (its `write_settings` raises `OSError`, the link is still a link, nothing exists at the link's target, the settings file is unchanged), name that case in Task 3's acceptance criteria, and say in Task 3 that a name held by a dangling link is reported and nothing is deleted. Add one test, `test_playwright_step_warns_when_the_settings_backup_fails`, for the new warning result of `configure_playwright_browser`: on Linux only, with the settings file holding a browser path that no longer exists, the lookup of an installed Chromium (`_newest_chromium`) replaced to return a file under `tmp_path` so that nothing is installed and no network is used, and the backup copy made to raise `OSError`, the first value of the result is `True`, the message names the settings file and the error, and the settings file's bytes are unchanged; name it in Task 2's acceptance criteria and make the count of tests agree.

## Inferred requirements (Pass 2)

{inferred}

## Grounding notes

- Reviewer 2 was launched on the haiku alias (pin `claude-haiku-5-5`), but its session record shows the model `gpt-6.1-sol` and its card self-reports `claude-fable-5-2`: identity mismatch (`identity_mismatch_suspected: true`). Reviewer 1's session record shows `claude-sonnet-5-6`, as pinned; its card self-reports Claude Fable 5.2 as well, so a self-report is not treated as proof of the model for either reviewer.
- The calibrators and the debate judge ran on the same model as the plan author (`claude-fable-5-2`); by their session records, both reviewers, the four advocates, the fault-finder and the merge executor ran on other models. Executor class not resolved.
- Round 2 of the debate used a fresh advocate per side, because the launch-level guard blocks follow-up messages to a helper session.
- Two commands were run for B1, both read-only: `grep -rn "_backup_path" src/ tests/` (seven source lines on standard output, five "binary file matches" lines on standard error, exit code 0) and the same with `-I` (the seven source lines only). `type grep` prints `/usr/bin/grep`. No test and no installer was run. Which compiled files are rewritten by which later command is read from the code, not observed.
- Invariant probe: no HIGH item; 1 MEDIUM and 4 LOW unaddressed items (`adversarial/adversarial/invariant-probe.md`). INV-001 is M6, INV-009 is M7, INV-013 is N2; INV-002 and INV-004 are carried into B1's repair text.
- Reviewer 2's citation of the review's own coverage table was flagged by the citation pre-check (the file is not in the input snapshot); N1 cites the source lines instead.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / {total}` = 0.00

## Recommendations

### Recommendation R-001: Repair B1 on a copy of the plan and review the copy again

- **File:** {PLAN}
- **Change:** Apply the change of the Reviser brief for B1 by the surgical route of the workflow skill.
- **Verifier:** The re-review marks B1 resolved and the plan gate of the workflow skill passes on the copy.
- **Linked deviation(s):** none (pre-execution review; finding B1)
- **Priority:** P0

### Recommendation R-002: Repair M1 to M8 in the one Medium pass

- **File:** the placed plan that replaces the one above
- **Change:** Apply the eight changes of the Reviser brief for M1 to M8.
- **Verifier:** The final review reports no blocking finding.
- **Linked deviation(s):** none (findings M1 to M8)
- **Priority:** P1

## Findings block

```findings-v2
{block}
```
"""
(OUT / "REPORT.md.draft").write_text(report, encoding="utf-8")
print("citations_total", total, "rows", rows, counts)
