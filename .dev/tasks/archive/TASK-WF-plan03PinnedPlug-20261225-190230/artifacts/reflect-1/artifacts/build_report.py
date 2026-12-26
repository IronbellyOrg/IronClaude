"""Write REPORT.md.draft for this review run from the merged findings (text below) and the coverage table.

Usage: build_report.py <citations_revalidated> <citations_dropped>
The findings block and the prose "Evidence" lines come from one list, so they cannot disagree.
"""

import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
ID = "TASK-WF-plan03PinnedPlug-20261225-190230"
PKG = ".dev/tasks/to-do/" + ID
PLAN = PKG + "/" + ID + ".md"
SRC = PKG + "/source.md"
SETUP = "src/superclaude/cli/install_user_setup.py"
TESTS = "tests/cli/test_install_user_setup.py"
REF = "docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md"
WATCH = "docs/designs/issue-watcher.md"
GUIDE = "docs/getting-started/installation.md"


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
    dict(id="B1", severity="MAJOR", blocking=True, category="unpassable-check", refs=["INF-021"],
         title="Blocking (Decision): Task 3 breaks an existing test that its own acceptance run must pass.",
         text="`test_settings_defaults_carry_old_ponytail_opt_out` ends by checking that the catalogue folder is not written for a user who switched off every catalogue plugin. To get there it switches off TypeSafe by hand, because Ponytail is already off. After Task 3 the defaults hold a third catalogue plugin, `understand-anything@ironclaude`, which the settings step adds as `true` to that home, so `install_plugins` writes the catalogue and the last assertion fails. Task 3 lists three places of the test file to update and this test is not one of them; its acceptance run names the Ponytail and TypeSafe tests as passing and cites this test only up to line 303, before the part that breaks. The full-file run of Task 6 (the source's acceptance check 3) fails the same way. Source: reviewer-1 F1 and reviewer-2 F3 (one defect), and the blind calibration of the first-pass card.",
         claim="Blocking (Decision): after Task 3 adds understand-anything@ironclaude to the defaults, test_settings_defaults_carry_old_ponytail_opt_out fails at its last assertion (the catalogue folder is written because the new catalogue plugin is on); Task 3 does not update the test, so its acceptance run and source acceptance check 3 cannot pass.",
         cites=[p(105, quote="the Ponytail and TypeSafe tests at `:122-176` and `:282-303`"), p(96, 100), p(89), p(172),
                c("code", TESTS, 304, 323), c("code", SETUP, 444), c("code", SETUP, 474, 478), s(65)]),
    dict(id="B2", severity="MAJOR", blocking=True, category="unpassable-check", refs=[],
         title="Blocking (Decision): the test filter of Task 3 selects a test that cannot pass before Task 5.",
         text="Task 3's acceptance command selects tests whose name holds `defaults`, `opt_out`, `pin`, `plugins` or `skill_creator`. The word `pin` also matches `test_playwright_installer_is_version_pinned`, which Task 2 adds and which fails until Task 5 changes the browser command. The criterion says the command passes and allows only the both-copies test to fail, so it cannot be met at the end of Task 3. That a word of the filter matches any part of a test name is how pytest's `-k` option works; no run on today's file shows it, because every existing test with `pin` in its name also holds `defaults` or `plugins`. Source: reviewer-1 F2, reviewer-2 F2 and the first-pass card F1 (one defect).",
         claim="Blocking (Decision): the -k filter of Task 3's acceptance command contains the word pin, which selects test_playwright_installer_is_version_pinned; that test fails until Task 5, and the criterion allows only the both-copies test to fail.",
         cites=[p(105, quote='-k "defaults or opt_out or pin or plugins or skill_creator"'), p(73), p(145), p(140),
                c("code", SETUP, 594)]),
    dict(id="M1", severity="MAJOR", blocking=False, category="missing-requirement", refs=["INF-022"],
         title="Medium: the fresh-install check of the source has no runner and no closing condition.",
         text="The source's acceptance check 4 (a fresh install on a throwaway workspace lists the new plugin id and the plugin loads) cannot be run by this work: the coordinator's order forbids the installer on this machine. The plan has the pull request say that the check was not run. It does not say who runs it, with which build, or that the sub-issue stays open until it has passed; and Task 6 calls its own logs \"the evidence for closing the issue\", although the by-hand run exercises the settings merge only. The coordinator's order for this work has the pull request name the sub-issue with a Refs line, which does not close it on merge; that is why this is not blocking (the plan and the source do not state that rule themselves). Source: reviewer-1 F3 and reviewer-2 F1 (one defect; reviewer-2's blocking flag was withdrawn by both Round 2 advocates), with two fault-finder items folded into the fix.",
         claim="Medium: source acceptance check 4 (fresh install on a throwaway workspace) is disclosed as not run, but the plan names no runner, no build and no closing condition, and Task 6 calls its logs the evidence for closing the issue.",
         cites=[s(66), p(34), p(166), p(169), s(90)]),
    dict(id="M2", severity="MAJOR", blocking=False, category="other", refs=[],
         title="Medium: nothing shows which commit Claude Code records for a plugin installed from a subfolder.",
         text="`install_plugins` treats a pinned plugin as out of date when the catalogue's commit is not among the commits recorded for it. Nothing on this machine shows which commit Claude Code records for a `git-subdir` plugin. If it records none, or another one, every later run would send the catalogue update and the plugin update over the network and never answer \"already installed\". On the install itself, the plan's not-verified text says only that `ref` and `sha` being honoured rests on documentation. No task of this plan rests on the answer. Source: reviewer-1 F4 and the first-pass card F2.",
         claim="Medium: install_plugins calls a pinned plugin stale when the catalogue sha is not among its recorded gitCommitSha values; which commit Claude Code records for a git-subdir plugin is unknown, and the plan's not-verified text does not ask the throwaway-workspace check to confirm a second run answers already installed.",
         cites=[c("code", SETUP, 462, 469), p(34), p(72), s(66)]),
    dict(id="M3", severity="MAJOR", blocking=False, category="missing-requirement", refs=["INF-030"],
         title="Medium: the plan drops half of the source's rule on how every run is isolated.",
         text="The source says every run and every test uses a temporary HOME and sets every other path override the code reads (`CLAUDE_CONFIG_DIR` and the like) before the code under test is imported. The plan keeps \"a temporary home and passes it explicitly\" and drops the rest. The functions the planned tests and the by-hand run call take the home as an argument, the plugin step removes `CLAUDE_CONFIG_DIR` from the environment it passes on, and the fixture of the planned browser test clears the two cache-folder variables the browser step reads, so no planned run behaves differently; that is why it is not blocking. Source: reviewer-2 F4 (its blocking flag was withdrawn by its own Round 2 advocate), with two fault-finder items folded into the fix. Not verified: nobody ran the test file with an empty home.",
         claim="Medium: source line 83 requires a temporary HOME and every other path override set before the code under test is imported; plan line 23 keeps only the temporary home passed explicitly.",
         cites=[s(83), p(23), p(63), p(169), c("code", SETUP, 244), c("code", SETUP, 533, 534), c("code", SETUP, 563, 566), c("code", TESTS, 1122, 1123)]),
    dict(id="M4", severity="MAJOR", blocking=False, category="other", refs=[],
         title="Medium: two documents this work does not edit will still say the Orca check raises.",
         text="After Task 6 the installer's Orca check no longer raises on an odd reply. The technical reference still lists the raising as a limitation and as open owner question C3, and the issue-watcher design says the original raises on a non-object entry. The plan limits documentation edits to the installation guide, which is right for this change, but the pull request text does not tell the reader that these statements become stale or that the change answers question C3. Source: reviewer-1 F5.",
         claim="Medium: after Task 6, the technical reference (open question C3 and its limitation rows) and the issue-watcher design (lines 106 and 640) still say _find_orca raises on a malformed reply; the plan neither edits them nor has the pull request say so.",
         cites=[c("code", REF, 2075), c("code", REF, 374), c("code", REF, 2034), c("code", REF, 2048),
                c("code", WATCH, 106), c("code", WATCH, 640), p(19), p(199), p(156, 159)]),
    dict(id="M5", severity="MAJOR", blocking=False, category="missing-requirement", refs=["INF-035"],
         title="Medium: the pull request text does not name the safety tests that are run again.",
         text="The source says that when a later deliverable edits a shared file writer or the shared function that starts programs, the safety tests of the earlier deliverables are run again and named in the pull request; the plan treats this work as such a case. The plan runs them in the regression gate and lists what the pull request must contain, but that list does not name them. Source: the blind calibration of the first-pass card; both Round 1 advocates graded it Medium.",
         claim="Medium: source line 87 requires the earlier deliverables' safety tests to be run again and named in the pull request; plan line 31 runs them, plan line 34 does not name them among the pull request contents.",
         cites=[s(87), p(31), p(34)]),
    dict(id="M6", severity="MAJOR", blocking=False, category="unpassable-check", refs=[],
         title="Medium: the by-hand run does not say where its settings file goes.",
         text="Task 6 puts \"a settings file\" in a temporary folder and passes that folder as the home. The settings step reads `.claude/settings.json` under the home. A file at the folder's root is not read: the new key is then added as `true`, and the Task 6 criterion on the by-hand log (new key `false`) fails. Source: the debate's fault-finder (INV-013).",
         claim="Medium: plan line 169 says a settings file in the temporary folder; apply_settings_defaults reads <home>/.claude/settings.json, so a file at the folder root is ignored and the criterion of plan line 175 fails.",
         cites=[p(169, quote="a settings file that holds only"), p(175), c("code", SETUP, 251)]),
    dict(id="N1", severity="MINOR", blocking=False, category="other", refs=[],
         title="Note: the review's own requirement table omits three ordering rules of the source.",
         text="The 42-row table of this review does not hold the source's rules on what goes before and after this work. The table is a review input; the plan states the two rules that bind later work (reviewer-2 F5).",
         claim="Note: the review's inferred-requirement table omits the ordering rules of source lines 94 and 108-112; the plan states them at line 30.",
         cites=[s(94), s(108, 112), p(30)]),
    dict(id="N2", severity="MINOR", blocking=False, category="other", refs=[],
         title="Note: the \"everything installed\" state of the both-copies test is described for the catalogue only.",
         text="If the test also has a plugin of the official marketplace on, that marketplace must be recorded as registered too, or a command is recorded on the second run (fault-finder, INV-002).",
         claim="Note: plan line 71 registers only the catalogue for the second run; with an official-marketplace plugin on, install_plugins would record a marketplace add.",
         cites=[p(71), c("code", SETUP, 501, 509)]),
    dict(id="N3", severity="MINOR", blocking=False, category="other", refs=["INF-009"],
         title="Note: where the notice does and does not appear.",
         text="The notice is also printed when the pinned install failed, so \"beside the pinned copy\" can be untrue for that run; the source asks for it whenever both ids are on. On a machine without the `claude` program no notice is printed, on purpose (fault-finder INV-005 and first-pass card F4).",
         claim="Note: the notice is printed on the failure return too (plan line 120) and not at all without the claude program (plan line 121); the source asks for it whenever both ids are on.",
         cites=[p(120, 121), s(39), c("code", SETUP, 434, 436), c("code", SETUP, 553, 557)]),
    dict(id="N4", severity="MINOR", blocking=False, category="other", refs=[],
         title="Note: the existing-user test would give the old user the new key in advance.",
         text="The test lists the catalogue ids by hand and gives the old user every other default plugin. Unless Task 3 adds the new id to that list, the test gives the old user the new key from the start; it still passes, but adding the key for an existing user is then never exercised (fault-finder, INV-009).",
         claim="Note: tests lines 183-186 list only Ponytail and TypeSafe as catalogue plugins and pre-seed every other default plugin; Task 3 does not say whether the new pinned id joins that list.",
         cites=[c("code", TESTS, 183, 186), p(96, 100)]),
    dict(id="N5", severity="MINOR", blocking=False, category="other", refs=[],
         title="Note: Task 7 gives a line range that covers only part of the Ponytail text.",
         text="The placement of the new paragraph is clear from the words (first-pass card F3).",
         claim="Note: plan line 188 cites lines 451-466 of the installation guide for the TypeSafe and Ponytail paragraphs; the Ponytail text runs beyond line 466.",
         cites=[p(188), c("code", GUIDE, 451, 466)]),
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

report = f"""# Reflect report (mode pre): plan {ID}

```yaml
contract_version: 1.9.0
status: success   # the debate converged (8 of 8 points, no HIGH invariant item open) and the evidence validator ran; the verdict on the plan is FAIL
mode: pre
tier_reached: 2
confidence_calibrated: 0.65   # blind calibration of the Tier 1 card (the two reviewer cards calibrated at 0.80 and 0.74; per-finding scores are in panel/cards)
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

Background: This is the review of the work plan for sub-issue 1801 (install the default Understand-Anything plugin from one fixed commit, download the browser with one fixed Playwright version, and stop odd Orca output from crashing a step) before any code is written. Two independent reviewers read the plan against its source text and the code, and a structured debate merged their findings.
What each answer does: No answer needed. The verdict is FAIL with two blocking findings, and the workflow repairs them on a copy of the plan and reviews the repaired plan again without asking anyone.
Risks: Both blocking findings are checks the plan sets for itself that a correct build could not pass; if they were left in, the executor would stop at Task 3. The six Medium findings are repaired afterwards in one separate pass. One thing stays open whatever the plan says: the fresh install on a throwaway workspace (the source's fourth check) cannot be run on this machine, so somebody else has to run it before the sub-issue is closed.

## Verdict

FAIL (merged verdict, adversarial merge, 8 of 8 debated points agreed, judge: the orchestrating session). Tier 2 ran because the source has no requirement ids the parser recognises (0 parsed, {rows} inferred), which forbids a Tier 1 stop. {counts['B']} blocking findings, {counts['M']} medium findings, {counts['N']} notes.

## Coverage

- Parsed requirements: none (the source's only labels are the three audit statements C-0390, C-0535 and C-0534, which the requirement-id pattern does not match), so `coverage_pct` is undefined for the parsed set.
- Inferred requirements: {rows}; the text matcher mapped 30 (`coverage_pct_union` 0.7143). The first-pass card read the 12 unmatched rows by hand: they are stated in the plan's Constraints section or in Tasks 1, 3 and 8, except the fresh-install check, which no task runs (M1), and the naming of the safety tests in the pull request (M5). The isolation rule of source line 83 is a matched row (INF-030), but the plan carries only half of it (M3).
- The five tests of the source (source.md:72-78) are in Task 2 (plan:69-74), with one more test the coordinator asked for (plan:72). Acceptance checks 1 to 3 of the source (source.md:63-65) are in Tasks 3, 6 and 7 (plan:103, plan:172, plan:196); check 4 is not run (M1).
- Machine-readable merged findings of the debate: `adversarial/merged-verdict.yaml` (B1, B2, M1 to M6 and its four notes N1 to N4). N5 here is not in that file: it comes from the first-pass card and was added by the judge. Panel artifacts: `panel/`. Reviewers: sonnet (analyzer), haiku alias (qa, see Grounding notes).

## Findings (after the debate)

### Blocking

{bullets('B', True)}

### Medium (warning; repaired only in the one Medium pass)

{bullets('M', True)}

### Notes

{bullets('N', False)}

## Reviser brief

Blocking finding ids: B1, B2. What each one calls for:

- **B1**: in Task 3, in the list under "update what this change makes untrue", add one item: "`:304-323`, in `test_settings_defaults_carry_old_ponytail_opt_out`: the test also sets `off["enabledPlugins"]["understand-anything@ironclaude"] = False` beside the TypeSafe line (`:310`), and the comment at `:307` says that every catalogue plugin is switched off." In the third acceptance criterion of Task 3, cite the Ponytail and TypeSafe tests at `:122-176` and `:282-323` instead of `:282-303`.
- **B2**: in the third acceptance criterion of Task 3, replace the filter by `-k "(defaults or opt_out or pin or plugins or skill_creator) and not playwright"` (the parentheses are needed: `and` binds tighter than `or`).

Medium finding ids (for the one Medium pass, after no blocking finding is open): M1 to M6. What each one calls for:

- **M1**: append to the Constraints line for whoever opens the pull request: "Under the same heading, also say that the by-hand result is a run of the settings merge only and is not acceptance check 4, and that sub-issue 1801 is not ready to close until check 4 has been run with a build of this branch (or of a branch that contains this change) on a throwaway workspace other than this machine, has passed, and its result is posted on the sub-issue. Name the sub-issue only with a `Refs` line. Ask the coordinator who runs check 4." In Task 6 replace "Then save the evidence for closing the issue:" with "Then save this build's evidence (closing the sub-issue also needs acceptance check 4, see Constraints):".
- **M2**: append to the same Constraints line: "Whoever runs check 4 also records the `gitCommitSha` held for `understand-anything@ironclaude` in that workspace's `~/.claude/plugins/installed_plugins.json`, runs `superclaude install` a second time and records the plugin step's whole message. Expected: the pinned commit and \\"already installed\\"; anything else is reported on the sub-issue before it is closed."
- **M3**: append to the Constraints line that bans runs against the real home: "Each pytest command a task of this plan names, and the Task 6 by-hand command, is started with a temporary home and no folder overrides, so that this holds before the code is loaded: `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=\\"$(mktemp -d)\\" pytest ...` (`python ...` for the by-hand command). The acceptance criteria below write these commands without that prefix for short. The executor's full run before the commit is not changed by this line." In Task 6, in the by-hand run, replace "one `uv run python` command calls" with "one command, started as the Constraints section says with `HOME` set to that folder, calls".
- **M4**: append to the Constraints line for whoever opens the pull request: "Say that `{REF}` (in several sections, including its open question C3) and `{WATCH}` (lines 106 and 640) still say the installer's Orca check raises on some odd replies, that this work does not change them, and that it makes the change question C3 asks about."
- **M5**: append to the same Constraints line: "Name `tests/cli/test_install_skill_safety.py` and `tests/cli/test_settings_write_safety.py` as the earlier safety tests that were run again."
- **M6**: in Task 6, in the by-hand run, replace "a settings file that holds only" with "a file `.claude/settings.json` in that folder that holds only".

## Inferred requirements (Pass 2)

{inferred}

## Grounding notes

- Reviewer 2 was launched on the haiku alias (pin `claude-haiku-5-5`), but its session record shows the model `gpt-6.1-sol`: identity mismatch (`identity_mismatch_suspected: true`). Reviewer 1's session record shows `claude-sonnet-5-6`, as pinned.
- The debate judge ran on the same model as the plan author (`claude-fable-5-2`). By their session records the four advocates ran on `claude-sonnet-5-6`; the calibrator of the first-pass card reported `claude-gw-tier1a[1m]`. Executor class not resolved.
- Round 2 of the debate used a fresh advocate per side, because the launch-level guard blocks follow-up messages to a helper session.
- One command was run, read-only: a collect-only run of the Task 3 filter on today's test file (37 of 72 tests selected). It does not by itself show that `pin` selects a test, because every selected name also holds another word of the filter; B2 rests on how pytest's `-k` option matches. No test was executed and no installer was run. That B1's test fails after Task 3 is read from the code (the catalogue is written whenever a wanted plugin is pinned), not observed.
- Invariant probe: no HIGH item; 3 MEDIUM and 5 LOW unaddressed items (`adversarial/adversarial/invariant-probe.md`). INV-003 and INV-004 are carried into M1's repair text, INV-007 and INV-008 into M3's; INV-013 is M6; INV-002, INV-005 and INV-009 are N2, N3 and N4.
- Reviewer 2's citation of the review's own requirement table was flagged by the citation pre-check (the file is not in the input snapshot); N1 cites the source lines instead.
- M3's repair names three environment variables; they are the folder overrides: the user-setup module reads `PLAYWRIGHT_BROWSERS_PATH` and `XDG_CACHE_HOME` and removes `CLAUDE_CONFIG_DIR` from what it passes on; other installer modules read further variables that are not folder overrides. Nobody ran the test file with an empty home, so whether every existing test passes that way is not verified.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / {total}` = 0.00

## Recommendations

### Recommendation R-001: Repair B1 and B2 on a copy of the plan and review the copy again

- **File:** {PLAN}
- **Change:** Apply the two changes of the Reviser brief for B1 and B2 by the surgical route of the workflow skill.
- **Verifier:** The re-review marks B1 and B2 resolved and the plan gate of the workflow skill passes on the copy.
- **Linked deviation(s):** none (pre-execution review; findings B1 and B2)
- **Priority:** P0

### Recommendation R-002: Repair M1 to M6 in the one Medium pass

- **File:** the placed plan that replaces the one above
- **Change:** Apply the six changes of the Reviser brief for M1 to M6.
- **Verifier:** The final review reports no blocking finding.
- **Linked deviation(s):** none (findings M1 to M6)
- **Priority:** P1

## Findings block

```findings-v2
{block}
```
"""
(OUT / "REPORT.md.draft").write_text(report, encoding="utf-8")
print("citations_total", total, "rows", rows, counts)
