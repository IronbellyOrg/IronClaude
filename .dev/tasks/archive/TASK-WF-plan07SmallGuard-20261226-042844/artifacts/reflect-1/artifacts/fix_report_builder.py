"""Apply the evidence validator's corrections to build_report.py (each old text must occur exactly once)."""
from pathlib import Path

f = Path(__file__).resolve().parent / "build_report.py"
t = f.read_text(encoding="utf-8")
R = [
    # 1, 2: when the entry inside .claude/ is replaced, and when a user's file is written over
    ("the check allows the write and the entry inside `.claude/` is replaced; with `--force` this also replaces an existing file of the user. A second layout gets through too: a skill folder under `.claude/skills` that is itself a link to a shared folder.",
     "the check allows the write; with `--force`, or when that entry is a broken link, the entry inside `.claude/` is replaced (the file it pointed at is left alone). A second layout gets through too: a skill folder under `.claude/skills` that is itself a link to a shared folder; there, with `--force`, an existing file of the user in that folder is written over."),
    ("so a scaffold path that enters .claude/ and leaves it again through a link is allowed and an entry inside .claude/ is replaced, against",
     "so a scaffold path that enters .claude/ and leaves it again through a link is allowed and, under --force or when the entry is a broken link, an entry inside .claude/ is replaced, against"),
    ("the planned check could still let the command replace an entry inside `.claude/`, including a file of the user when `--force` is given.",
     "the planned check could still let the command replace an entry inside `.claude/` (with `--force`, or when that entry is a broken link), and in one layout write over a file of the user."),
    # 3
    ("findings B1 to B5 are about whether those checks can fail for a wrong build.",
     "findings B2, B3 and B4 are about whether those checks can fail for a wrong build; B1 is a gap in the planned check itself and B5 a behaviour the plan states."),
    # 4
    ("or in the plan's Constraints section, except INF-027 (the prepared home for by-hand checks, finding M1).",
     "or in the plan's Constraints section, with two exceptions: INF-027 (the prepared home for by-hand checks, finding M1), and INF-021 (new tests go in new files where possible): the plan puts the tests into the three existing files that the source's own test table names and does not say why; the debate raised no finding on it."),
    # 5
    ("the record then says not complete and not fresh. Today the next run downloads again and sets the mark. The planned reuse leaves the mark as it is, so the previous version is deleted in that same run,",
     "the record then says not complete, and the mark is whatever it was before (false once an earlier clean-up has cleared it). Today the next run downloads again and sets the mark. The planned reuse leaves the mark as it is, so with a cleared mark the previous version is deleted in that same run,"),
    ("fresh is false, so prune_old_versions deletes the previous version in the same run (install_codegraph.py:375-380) instead",
     "fresh is left as it was (false once an earlier prune cleared it), so prune_old_versions deletes the previous version in the same run (install_codegraph.py:375-399) instead"),
    ('c("code", CG, 375, 380)]),\n    dict(id="B6"', 'c("code", CG, 375, 399)]),\n    dict(id="B6"'),
    # 6
    ("and these tests give one, so no real home is touched.",
     "and these tests give one (one existing test gives none and replaces the home folder itself), so no real home is touched."),
    ("cites=[p(22), p(34), s(61),", "cites=[p(22), p(34, 49), s(61),"),
    # 7, 8
    ("made before the run; the rest of the command prefix stays.')",
     "made before the run, and the summary also holds a listing of that home before and after the run. The "
     "Constraints sentence on the command prefix says that the Task 2 by-hand command uses that seeded home in "
     "place of the empty `mktemp` home; the rest of the prefix stays.')"),
    # 9
    ("nor `refs/README.md` exists under `project-guidance`; \"entry-link\" that",
     "nor `refs/README.md` exists under `project-guidance` (`Path.exists()`, which follows links, so the link to "
     "a missing file counts as not existing); \"entry-link\" that"),
    # 11, 12 and the validator's own note
    ("both advocates accepted all seven. Six are",
     "both advocates accepted all seven (the second qualified one detail of INV-003). Six are"),
    ("- No command was run against the code in this review:",
     "- Evidence validator (sonnet alias): 75 citations re-read (45 in the findings block, 30 inferred-requirement rows), none dropped, two corrected (the line range of B5's last citation and of M2's plan citation). It named twelve statements outside the citations that were wrong, too broad or incomplete; eleven were corrected in this report before it was published (among them: when the entry inside `.claude/` is replaced, what the installer's record holds after a stopped upgrade, and two gaps in the change text of M1). The twelfth stays as it is: the quote rows INF-020, INF-022 and INF-024 cut the source sentence without marking the cut; the quoted words are exact.\n- No command was run against the code in this review:"),
]
for old, new in R:
    assert t.count(old) == 1, (t.count(old), old[:60])
    t = t.replace(old, new)
f.write_text(t, encoding="utf-8")
print("replaced", len(R))
