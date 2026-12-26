"""Coverage matrix for the plan review (UC-1). Pass 1 regex ids, Pass 2 quote-pinned rows,
containment matching at 0.6 (pure string arithmetic). Run: uv run python coverage.py <spec> <plan>"""
import re
import sys

spec_path, plan_path = sys.argv[1], sys.argv[2]
spec = open(spec_path).read().split("\n")
plan = open(plan_path).read()

ID_RE = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")
STOP = set(
    "a an the and or but nor so yet of in on at to for from by with without into onto over under "
    "is are was were be been being am do does did has have had will would shall should may might "
    "can could must it its this that these those as if then than not no".split()
)


def words(text):
    return {w for w in re.findall(r"[a-z0-9_./-]+", text.casefold()) if w not in STOP and len(w) > 1}


# tasks: number -> body text
tasks = {}
for m in re.finditer(r"^## Task (\d+):.*?(?=^## (?:Task|Phase) |\Z)", plan, re.S | re.M):
    tasks[int(m.group(1))] = m.group(0)
constraints = re.search(r"^## Constraints.*?(?=^## Phase )", plan, re.S | re.M).group(0)

# Pass 1
parsed = []
for line in spec:
    for tok in ID_RE.findall(line):
        if tok not in parsed:
            parsed.append(tok)
rows = []
for rid in parsed:
    hit = sorted(n for n, body in tasks.items() if re.search(r"\b%s\b" % re.escape(rid), body))
    rows.append((rid, "parsed", hit, "exact" if hit else "none", "", 0))

# Pass 2: (spec line number, verbatim quote or None for the whole line without its bullet)
INF = [
    (17, "the fix may not make any command allowed that either guard refuses today."),
    (23, None),
    (24, "Line 584: add `LL_PN=orca-ide` to the assignments on the line that sets `LL_SA=0`."),
    (24, "Do not use the name `LL_SI`: the script already uses it as a word index."),
    (25, None),
    (26, None),
    (27, "Line 645: the literal word `orca` inside the pattern `LL_RE_CALL` becomes `${LL_PN}`."),
    (28, None),
    (32, None),
    (33, "The refusal text is pinned by a test and stays as it is (coordinator's decision for this issue)."),
    (37, "must be byte-for-byte equal to the source files after the change."),
    (41, "`GUARD_VERSION_LINE` becomes the version 7 line. The pre-push hook version on the next line stays 6"),
    (42, "the pinned line becomes version 7. The loop of old stamps at line 4931 gains `\"6\"`."),
    (42, "The test names stay as they are, including `test_the_guard_and_its_mirror_carry_stamp_six_and_agree`"),
    (43, "one more case is added to the same list in which the installed guard reads version 6 and the claim is refused as stale with the reinstall hint."),
    (44, "Each sentence is updated to version 7 and says what version 7 adds (the name `orca-ide`). Sentences about the pre-push hook version stay."),
    (45, "are updated to say that `orca-ide` is now seen by both guards (issue 1853) and that `orca-dev` and `orca.cmd` are still not seen."),
    (46, "account for every hit: changed, or left with a stated reason."),
    (50, "the new tests are written and run before any script line changes, and the failing run is saved as evidence under the plan's artifacts folder."),
    (54, "the `orca-ide` form of every call that the existing lists refuse under `orca`, in three shapes"),
    (54, "Prefer a name-swapped re-run of the existing refuse lists (a helper that replaces the program word) over hand-copied rows, and assert refusal wherever the `orca` row is refused."),
    (55, None),
    (60, None),
    (63, "`orca-ide orchestration send --body \"orca orchestration send\" --subject \"orca-ide orchestration send\"`"),
    (64, "Two calls in one command, one under each name, in both orders"),
    (65, None),
    (69, None),
    (70, None),
    (71, "`orca orchestration send --body \"orca orchestration send\"`"),
    (72, None),
    (73, None),
    (75, "Not pinned either way, on purpose: commands with an empty `()` between two calls that are allowed today and stay allowed"),
    (77, None),
    (79, "here it is turned around: the `orca` form is allowed and the `orca-ide` form is refused. Its rewrite of `BLOCK_MESSAGE` is dropped."),
    (98, None),
    (104, None),
    (106, "shows no command that was refused and is now allowed; the comparison output is saved under the plan's artifacts folder."),
    (107, None),
    (108, None),
    (110, None),
    (111, "`make sync-dev` was run after the source edits, and `make verify-sync`, `make lint` and `make test` pass."),
    (111, "A test that fails for a reason unrelated to this change is recorded with evidence that it fails the same way on the base commit."),
    (112, None),
    (113, None),
    (115, None),
    (119, None),
    (155, None),
    (156, None),
]

bad = 0
for i, (ln, quote) in enumerate(INF, 1):
    line = spec[ln - 1]
    if quote is None:
        quote = re.sub(r"^- ", "", line.strip())
    if quote not in line:
        print("INVALID QUOTE", i, ln, quote)
        bad += 1
        continue
    qw = words(quote)
    best_n, best_r = None, 0.0
    for n in sorted(tasks):
        r = len(qw & words(tasks[n])) / len(qw)
        if r > best_r:
            best_n, best_r = n, r
    cr = len(qw & words(constraints)) / len(qw)
    hit = [best_n] if best_r >= 0.6 else []
    rows.append(("INF-%03d" % i, "inferred", hit, "containment" if hit else "none", "%s:%d" % (spec_path, ln), round(best_r, 2), round(cr, 2), best_n, quote))

print("| id | source | matched tasks | method | citation | best ratio | constraints ratio | best task | quote |")
print("|---|---|---|---|---|---|---|---|---|")
for r in rows:
    r = list(r) + [""] * (9 - len(r))
    print("| " + " | ".join(str(x).replace("|", "\\|") for x in r) + " |")
p = [r for r in rows if r[1] == "parsed"]
u = rows
print()
print("parsed_total=%d parsed_matched=%d" % (len(p), sum(1 for r in p if r[2])))
print("union_total=%d union_matched=%d" % (len(u), sum(1 for r in u if r[2])))
print("inferred_count=%d invalid_quotes=%d" % (len(u) - len(p), bad))
print("unmapped_union=" + ",".join(r[0] for r in u if not r[2]))
