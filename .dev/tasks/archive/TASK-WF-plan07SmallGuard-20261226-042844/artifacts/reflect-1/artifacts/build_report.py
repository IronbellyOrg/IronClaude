"""Write REPORT.md.draft for this review run from the merged findings (text below) and the coverage table.

Usage: build_report.py <citations_revalidated> <citations_dropped>
The findings block and the prose "Evidence" lines come from one list, so they cannot disagree.
"""

import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
ID = "TASK-WF-plan07SmallGuard-20261226-042844"
PKG = ".dev/tasks/to-do/" + ID
PLAN = PKG + "/" + ID + ".md"
SRC = PKG + "/source.md"
INIT = "src/superclaude/cli/init_lite.py"
CG = "src/superclaude/cli/install_codegraph.py"
AGENTS = "src/superclaude/cli/install_agents.py"
TEMPLATES = "src/superclaude/cli/install_templates.py"
T_KEEP = "tests/cli/test_install_keep.py"

FIX_B1 = (
    'In Task 2, the bullet on the check: a scaffold target is refused when `_is_protected_context_path` is true for '
    'it, or when a new private helper `_leads_into_claude(root, target.parent)` is true. The helper sits beside the '
    'unchanged `_is_protected_context_path`, follows the folder path one link at a time (absolute and relative '
    'links, `..` parts, at most 40 links, a loop is refused) and returns true as soon as a path on the way lies '
    'under `root/.claude`. Its code is in `adversarial/adversarial/round2-variant-2.md`; it has never been run and '
    'the plan says so. In Task 1, the scaffold test has four cases, all from `_make_project(tmp_path)`: '
    '"project-guidance" (`.dev/superclaude/project-guidance` is a link to `.claude/skills`); "refs" '
    '(`project-guidance/` is a real folder and `refs` in it links to `.claude/skills`); "entry-link" '
    '(`project-guidance/` is real, `refs` links to `.claude/skills/x`, and `.claude/skills/x/README.md` is a link '
    'to the missing `tmp_path / "missing.md"`); "linked-skill" (`project-guidance` is the relative link `../alias`, '
    '`.dev/alias` is the relative link `../.claude/skills/x`, `.claude/skills/x` links to `tmp_path / "shared-x"`, '
    '`shared-x/SKILL.md` holds user text, and the run adds `--force`). Each case records every path under '
    '`.claude/`, folders included, with the bytes of each file (`None` for anything else; follow no link out), runs '
    'the command and asserts: exit code 1; the output holds `Refusing to write` and `are read-only`; the record is '
    'unchanged; no output line starts with `Scaffold: `. The first three cases also assert that neither `SKILL.md` '
    'nor `refs/README.md` exists under `project-guidance` (`Path.exists()`, which follows links, so the link to a missing file counts as not existing); "entry-link" that `README.md` is still a link; '
    '"linked-skill" instead that `shared-x` holds only `SKILL.md`, with the same bytes. "Both cases" becomes "all '
    'four cases" in Task 1 and Task 2, and "the five failing cases" becomes "the seven failing cases". The Goal, the '
    'Constraints and the changelog bullet state the limit: a link that points straight at a folder outside '
    '`.claude/`, which a link inside `.claude/` also points to, is not checked.')
FIX_B2 = (
    'In Task 1, replace the text of the reuse test after "a first `cg.acquire(run)` succeeds with one download." '
    'with: "Then delete `~/.codegraph/current` and `cg.pointer_path()`, and rewrite the receipt with `complete` false '
    'and `fresh` false. A second `cg.acquire(run)` succeeds; `len(urls)` is still 1; the returned launcher is '
    '`(vdir(box.home) / "bin/codegraph").resolve()`; the user\'s link still points at the other stub; `complete` and '
    '`fresh` are true in the receipt; `current` points at the version folder again; the pointer file holds the '
    'launcher path. A third call with nothing changed leaves `fresh` true. Last, set `fresh` false in the receipt, '
    'delete `~/.local/bin/codegraph` and call a fourth time: `len(urls)` is still 1, `fresh` is still false, and '
    'that link points at the version folder\'s `bin/codegraph`. Keep this order: once that link exists, a later '
    'call never reaches the reuse path."')
FIX_B3 = (
    'In Task 1, add to the bullet on `kept_note`: "In `test_plain_install_keeps_the_edit_and_makes_no_backup`, set '
    '`other = row.victims(target)[-1]` and call `_edit(other)` before the plain install. When `row.kept_note`, also '
    'assert (with `from itertools import takewhile`): `after = message.split("differ from this version", '
    '1)[1].splitlines()[1:]`, `list(takewhile(lambda line: line.startswith("   - "), after)) == [f"   - '
    '{row.key(f, target)}" for f in (victim, other)]`, and `"  2 kept " in message`." Replace "Nothing else in the '
    'file changes." with "The only other changes are that second edit, those assertions, their import and the home '
    'fixture of the Constraints section." In Task 4, the criterion becomes: "A kept file that equals the shipped one '
    'is not named: the list under the note holds exactly the two edited files in all three rows, the count says 2, '
    'and the three cases of `test_plain_install_of_unedited_files_prints_no_note` pass."')
FIX_B4 = (
    'In Task 1, the scaffold test also asserts in every case that `.dev/superclaude/context-audit.md` does not '
    'exist. In Task 2, the by-hand step says: "A listing of the files under the scratch project\'s `.claude/` and '
    '`.dev/superclaude/` before and after the run is added to the summary", and the criterion on '
    '`./artifacts/t2-byhand.md` names both folders.')
FIX_B5 = (
    'In Task 3, replace "The receipt\'s `fresh` value is left as it is." with "When the receipt as read was not '
    '`complete` (an earlier run stopped part way), `fresh` is set to true, so the previous version is kept one more '
    'run, as after a download; otherwise `fresh` is left as it is." The reuse test of B2 checks all three: not '
    'complete gives true, a true mark stays true, a false mark stays false.')
FIX_B6 = (
    'In Task 1, replace "no test reads or writes outside `tmp_path` and none uses the network" with "no test writes '
    'outside `tmp_path` or reads the user\'s real home folder (reading shipped package files and repository files '
    'is allowed), and none uses the network".')
FIX_M1 = (
    'In Task 2, the by-hand command\'s `HOME` is the seeded throwaway home of source.md:69-74 (with its '
    '`settings.json` and `hooks/mine.sh`), made before the run, and the summary also holds a listing of that home before and after the run. The Constraints sentence on the command prefix says that the Task 2 by-hand command uses that seeded home in place of the empty `mktemp` home; the rest of the prefix stays.')
FIX_M2 = (
    'In the Constraints line on the real home folder, say how every test gets a home under `tmp_path`: '
    '`tests/cli/test_install_codegraph.py` has the fixture `box`; `tests/cli/test_init_lite.py` and '
    '`tests/cli/test_install_keep.py` each gain an autouse fixture that runs `monkeypatch.setenv("HOME", '
    'str(tmp_path / "home"))`. Task 1 names that fixture.')
FIX_M3 = (
    'In Task 1, end the scaffold test with: "Last, in case "project-guidance", the same command without `--scaffold` '
    'exits 0 and writes the report."')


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
    dict(id="B1", severity="MAJOR", blocking=True, category="safety", refs=["C-0525"],
         title="Blocking (Safety): the planned scaffold check can still let a write into `.claude/` through.",
         text="Affected action: `superclaude init-lite --scaffold`. The planned check asks where the whole target path ends up after every link is followed. The write does not follow the last link: it replaces that entry. So when a folder of the scaffold path links into `.claude/` and the entry there is itself a link that leads out again, the check allows the write; with `--force`, or when that entry is a broken link, the entry inside `.claude/` is replaced (the file it pointed at is left alone). A second layout gets through too: a skill folder under `.claude/skills` that is itself a link to a shared folder; there, with `--force`, an existing file of the user in that folder is written over. Today's code does the same; the defect is that the plan's Goal and changelog text would say it is fixed. The repair is a small helper that follows the folder path one link at a time. The debate's fault-finder showed that the test cases must also hold a chain of two relative links, an existing user file under `--force` and folders in the before-and-after record, or a wrong build passes (INV-001, INV-002, INV-007). Source: reviewer-1 F1.",
         claim="Blocking (Safety): the check of plan line 64 resolves the whole target path (init_lite.py:206) while the write replaces the last entry itself (init_lite.py:233) and writes over an existing file under --force (init_lite.py:276-278), so a scaffold path that enters .claude/ and leaves it again through a link is allowed and, under --force or when the entry is a broken link, an entry inside .claude/ is replaced, against plan lines 15 and 124 and source line 15.",
         cites=[p(64), p(38), p(15), p(124), s(15), s(25), c("code", INIT, 206), c("code", INIT, 233),
                c("code", INIT, 276, 278)]),
    dict(id="B2", severity="MAJOR", blocking=True, category="missing-requirement", refs=["C-0526"],
         title="Blocking (Decision): the reuse test passes for a build that does not set the links again or mark the record complete.",
         text="The source says that a reused copy gets its links set again and its record (the receipt) marked complete. In the planned test the first install has already done both, so the assertions on them hold whatever the reuse code does. A reuse path that only returns success passes, and no other listed test reaches that path. The pointer file is unchecked for the same reason. The command link in the user's `.local/bin` belongs to the user in every call of the test, so no call shows that it is set again either (the fault-finder's INV-004). Source: reviewer-1 F2.",
         claim="Blocking (Decision): in the test of plan line 42 the first install already sets the current link and complete (install_codegraph.py:351-353), so a reuse path that sets no link, writes no pointer and marks nothing passes Task 3's test, against source line 26; _flip_links leaves the user's command link alone in every call (install_codegraph.py:251-264).",
         cites=[p(42), p(86), s(26), c("code", CG, 351, 353), c("code", CG, 251, 264)]),
    dict(id="B3", severity="MAJOR", blocking=True, category="missing-requirement", refs=["C-1239"],
         title="Blocking (Decision): no check reads which files the new note names.",
         text="The existing test looks only for the words `differ from this version`, and the new guard test edits no file. A build passes everything if it prints the header with no names, or lists every skipped file as soon as one differs. Task 4 nevertheless offers the guard test as the proof that unchanged files are not named. With one edited file a build that names only the first differing file would still pass, so the repaired test edits two files (the fault-finder's INV-003). Source: reviewer-1 F3.",
         claim="Blocking (Decision): test_plain_install_keeps_the_edit_and_makes_no_backup checks only the header words (tests/cli/test_install_keep.py:432) and the guard of plan line 48 edits no file, so no check reads the names under the note although plan line 110 cites the guard as proof and plan line 15 requires every differing kept file to be named.",
         cites=[p(47, 49), p(110), p(15), s(27), c("code", T_KEEP, 425, 434)]),
    dict(id="B4", severity="MAJOR", blocking=True, category="missing-requirement", refs=["C-0525"],
         title="Blocking (Decision): nothing checks that a refused run writes no report file.",
         text="Task 2 requires that a refused run writes nothing, the report file included, and the source says the check comes before writing anything. The planned test does not assert that the report file is absent, and the by-hand listing covers only `.claude/`. Today's code writes the report first and the scaffold files second. A build that keeps that order and refuses only inside the scaffold step passes every check and still writes the report. Source: reviewer-1 F4 and the first-pass card F1 (one defect).",
         claim="Blocking (Decision): plan line 73 requires no report file after a refusal and source line 25 says before writing anything, but the test of plan line 38 and the by-hand listing of plan line 69 do not look for the report; today's order is report first (init_lite.py:354), scaffold second (init_lite.py:359).",
         cites=[p(73), p(38), p(69), s(25), c("code", INIT, 354, 359)]),
    dict(id="B5", severity="MAJOR", blocking=True, category="other", refs=["C-0526"],
         title="Blocking (Decision): leaving the `fresh` mark as it is can delete the previous version one run early.",
         text="`fresh` is the mark in the installer's record that keeps the previous codegraph version for one more run after an upgrade. An upgrade can stop after the new folder is in place and before the last write of the record; the record then says not complete, and the mark is whatever it was before (false once an earlier clean-up has cleared it). Today the next run downloads again and sets the mark. The planned reuse leaves the mark as it is, so with a cleared mark the previous version is deleted in that same run, possibly while a session still uses it. The window is narrow: it needs a run that stopped before the command link moved, or a command link the user owns. Reviewer 1 graded this Medium; both sides of the debate raised it, because the plan states the behaviour in so many words. Source: reviewer-1 F5.",
         claim="Blocking (Decision): plan line 86 says the receipt's fresh value is left as it is on reuse; after an upgrade that stopped between the complete=False write (install_codegraph.py:343) and the final write (install_codegraph.py:352), fresh is left as it was (false once an earlier prune cleared it), so prune_old_versions deletes the previous version in the same run (install_codegraph.py:375-399) instead of keeping it one more run.",
         cites=[p(86), c("code", CG, 343), c("code", CG, 352), c("code", CG, 375, 399)]),
    dict(id="B6", severity="MAJOR", blocking=True, category="unpassable-check", refs=[],
         title="Blocking (Decision): one acceptance criterion of Task 1 cannot be met.",
         text="Task 1 says no test reads or writes outside the test's temporary folder. The kept-file tests run the real installers, which read the shipped package files in the repository. A literal check of the criterion fails for a correct build. Source: reviewer-2 F3.",
         claim="Blocking (Decision): plan line 52 forbids every read outside tmp_path, but the kept-file tests the plan requires call the real installers, which read and copy shipped package files (install_agents.py:31-39, 70-71), so the criterion cannot pass.",
         cites=[p(52), p(47), c("code", AGENTS, 31, 39), c("code", AGENTS, 70, 71)]),
    dict(id="M1", severity="MAJOR", blocking=False, category="missing-requirement", refs=["INF-027"],
         title="Medium: the by-hand check uses an empty temporary home, not the prepared one the source names.",
         text="The source says by-hand checks use a throwaway home that already holds a settings file and a personal hook. The plan's by-hand command uses an empty temporary home. The command reads no home folder, so no result changes; the saved evidence cannot show that the prepared home stayed untouched. Reviewer 2 graded this blocking and reviewer 1 a note; both sides of the debate settled on Medium. Source: reviewer-1 F6, reviewer-2 F2 and the first-pass card F2 (one defect).",
         claim="Medium: the by-hand command of plan line 69 runs with the empty mktemp home of plan line 22, not the seeded throwaway home of source lines 69-74.",
         cites=[p(69), p(22), s(69, 74)]),
    dict(id="M2", severity="MAJOR", blocking=False, category="missing-requirement", refs=["INF-016"],
         title="Medium: one temporary home for the whole test run, not one per test.",
         text="The source says every test uses a temporary home under the test's own temporary folder. The plan says so too, then supplies one temporary home for the whole run through the command prefix. Two of the three test files set no home of their own. The installers read the home folder only when no target folder is given, and these tests give one (one existing test gives none and replaces the home folder itself), so no real home is touched. Reviewer 2 graded this blocking; both sides settled on Medium. Source: reviewer-2 F1.",
         claim="Medium: plan line 22 says every test uses a home under tmp_path but supplies one mktemp home per run; source line 61 asks for a home under the test's temporary folder; the installers read Path.home() only without a target (install_agents.py:29).",
         cites=[p(22), p(34, 49), s(61), c("code", AGENTS, 29)]),
    dict(id="M3", severity="MAJOR", blocking=False, category="other", refs=[],
         title="Medium: no test shows that the new check stays off when the scaffold option is not used.",
         text="Task 2 says the check runs only in a run with `--scaffold`. No test runs the plain command on a project whose scaffold folder is a link. A build that checks on every run passes all tests and makes the plain audit refuse. Source: the debate's fault-finder (INV-006), accepted by both sides.",
         claim="Medium: plan line 64 limits the new check to runs with --scaffold, but the test of plan line 38 never runs the command without --scaffold on a linked project, so a build that refuses on every run passes.",
         cites=[p(64), p(38)]),
    dict(id="N1", severity="MINOR", blocking=False, category="other", refs=[],
         title="Note: wrong line numbers for the templates block.",
         text="Task 4 cites the \"Skipped\" block of the templates installer as lines 101-106; it is lines 100-105. Source: reviewer-1 F7.",
         claim="Note: plan line 103 cites the templates Skipped block as :101-106; it is install_templates.py:100-105.",
         cites=[p(103), c("code", TEMPLATES, 100, 105)]),
    dict(id="N2", severity="MINOR", blocking=False, category="other", refs=[],
         title="Note: a dry run is left unchecked on purpose.",
         text="A `--dry-run --scaffold` run on a linked project reports no refusal. It writes nothing, and the plan says it is unchecked. No change. Source: the first-pass card F3.",
         claim="Note: plan line 64 leaves a --dry-run run unchecked; a dry run returns before any write (init_lite.py:348-352).",
         cites=[p(64), c("code", INIT, 348, 352)]),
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
status: success   # the debate converged (15 of 15 points; the three HIGH items of the fault-finder were settled in a third round) and the evidence validator ran; the verdict on the plan is FAIL
mode: pre
tier_reached: 2
confidence_calibrated: 0.62   # blind calibration of the Tier 1 card; per-finding scores of the two reviewer cards are in panel/cards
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

Background: This is the review of the work plan for issue 1766, part 07, before any code is written. The plan covers three small installer changes: `superclaude init-lite --scaffold` refuses to write into the project's `.claude/` folder through a link; the codegraph install step reuses a copy it already installed instead of downloading it again; and a plain install names the kept agents and templates that differ from the shipped files. Two independent reviewers read the plan against its source text and the code, and a structured debate merged their findings.
What each answer does: No answer needed. The verdict is FAIL with six blocking findings. At a first review that many blocking findings means the workflow writes the plan again from its source plus these findings, and reviews the new plan, without asking anyone.
Risks: One blocking finding is a safety gap: the planned check could still let the command replace an entry inside `.claude/` (with `--force`, or when that entry is a broken link), and in one layout write over a file of the user. Four are checks that a wrong build would pass (the reuse of the codegraph copy, the names in the new note, the report file after a refusal) or a stated behaviour that deletes the previous codegraph version one run early. One is a check that a correct build could not pass. Nobody has run a test or the proposed link-following helper; every prediction here comes from reading the code.

## Verdict

FAIL (merged verdict, adversarial merge, 15 of 15 debated points agreed, judge: the orchestrating session). Tier 2 ran because the source has no requirement ids the parser recognises (0 parsed, {rows} inferred), which forbids a Tier 1 stop. {counts['B']} blocking findings, {counts['M']} medium findings, {counts['N']} notes.

## Coverage

- Parsed requirements: none (the source's only labels are audit statements such as C-0525, which the requirement-id pattern does not match), so `coverage_pct` is undefined for the parsed set.
- Inferred requirements: {rows}; the text matcher mapped 15 (`coverage_pct_union` 0.5). The first-pass card read the 15 unmatched rows by hand (`reflection-card.yaml`, `unmapped_reading`): the behaviour each one names is in Tasks 1 to 5 or in the plan's Constraints section, with two exceptions: INF-027 (the prepared home for by-hand checks, finding M1), and INF-021 (new tests go in new files where possible): the plan puts the tests into the three existing files that the source's own test table names and does not say why; the debate raised no finding on it. INF-016 (a temporary home under each test's folder) is a matched row that is carried only in part (finding M2).
- The source's tests and both acceptance checks each have a task; findings B2, B3 and B4 are about whether those checks can fail for a wrong build; B1 is a gap in the planned check itself and B5 a behaviour the plan states.
- Machine-readable merged findings of the debate: `adversarial/merged-verdict.yaml` (B1 to B6, M1 to M3, N1, N2). Panel artifacts: `panel/`. Reviewers: sonnet (analyzer), haiku alias (qa, see Grounding notes).

## Findings (after the debate)

### Blocking

{bullets('B', True)}

### Medium (warning)

{bullets('M', True)}

### Notes

{bullets('N', False)}

## What each finding calls for

The new plan must carry these changes. Blocking finding ids: B1 to B6.

- **B1**: {FIX_B1}
- **B2**: {FIX_B2}
- **B3**: {FIX_B3}
- **B4**: {FIX_B4}
- **B5**: {FIX_B5}
- **B6**: {FIX_B6}

Medium finding ids: M1 to M3. Text the new plan must not repeat:

- **M1**: {FIX_M1}
- **M2**: {FIX_M2}
- **M3**: {FIX_M3}

## Follow-up outside this plan

- The report write of `init-lite` has the same older limit the scaffold write had: a report path that reaches `.claude/` through a link inside it is not refused in every layout. Both sides of the debate graded it Medium and outside this plan (extra point E-4). It is not counted as a finding on the plan; it goes on the follow-up list for the coordinator.

## Inferred requirements (Pass 2)

{inferred}

## Grounding notes

- Reviewer 2 was launched on the haiku alias (pin `claude-haiku-5-5`), but its session record shows the model `gpt-6.1-sol`: identity mismatch (`identity_mismatch_suspected: true`). Reviewer 1's session record shows `claude-sonnet-5-6`, as pinned.
- The blind calibrator did not run on the opus alias: the owner's word of 2026-12-25 is "Opus 5.6 should be avoided in general with sonnet 5.6 being the go to". The calibrator of reviewer 1's card was launched on the haiku alias; its session record shows `gpt-6.1-sol`, and it was not blind: it opened the cited files. Its scores were used as it returned them (`calibrator_diversity: degraded`).
- The debate judge ran on the same model as the plan author (`claude-fable-5-2`). The advocates, the fault-finder and the merge executor ran on the sonnet alias. Executor class not resolved.
- Rounds 2 and 3 of the debate used a fresh advocate per side, because the launch-level guard blocks follow-up messages to a helper session.
- The debate's fault-finder returned three HIGH items against the Round 2 agreement (INV-001: the scaffold test cases hold no chain of links; INV-002: no case has an existing file under `--force`; INV-003: one edited file does not show that every differing file is named). A third round was run for its seven open items; both advocates accepted all seven (the second qualified one detail of INV-003). Six are in the repairs of B1, B2, B3 and B5; one is finding M3 (`adversarial/adversarial/invariant-probe.md`). Two wording choices were made by the judge: the count text of B3 and the order of the calls in B2.
- Evidence validator (sonnet alias): 75 citations re-read (45 in the findings block, 30 inferred-requirement rows), none dropped, two corrected (the line range of B5's last citation and of M2's plan citation). It named twelve statements outside the citations that were wrong, too broad or incomplete; eleven were corrected in this report before it was published (among them: when the entry inside `.claude/` is replaced, what the installer's record holds after a stopped upgrade, and two gaps in the change text of M1). The twelfth stays as it is: the quote rows INF-020, INF-022 and INF-024 cut the source sentence without marking the cut; the quoted words are exact.
- No command was run against the code in this review: no test, no installer, no by-hand command. The citation pre-check of the reviewer cards checked 22 citations and flagged none.
- Not verified: that the helper of B1 behaves as described, that the seven named test cases fail on today's code and the five others pass, and that the home fixture of M2 leaves the existing tests of both files passing. All three come from reading the code.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / {total}` = 0.00

## Recommendations

### Recommendation R-001: Write the plan again from its source plus these findings and review the new plan

- **File:** {PLAN}
- **Change:** Regenerate route of the workflow skill: a new package from `source.md` plus a section that lists B1 to B6 to fix and M1 to M3 as text the new plan must not repeat.
- **Verifier:** The review of the new plan reports no blocking finding and the plan gate of the workflow skill passes.
- **Linked deviation(s):** none (pre-execution review; findings B1 to B6, M1 to M3)
- **Priority:** P0

## Findings block

```findings-v2
{block}
```
"""
(OUT / "REPORT.md.draft").write_text(report, encoding="utf-8")
print("citations_total", total, "rows", rows, counts)
