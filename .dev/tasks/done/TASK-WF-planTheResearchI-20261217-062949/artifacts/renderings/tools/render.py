"""Render the incumbent template and the three variants on the three samples (issue 961, Task 8, attempt 3).

No sentence is written by hand: every filled piece of text is a quote taken from the claim cell of a cited fact-sheet
row, parsed from the sheet when this script runs, and printed with an inline mark [fact N.M]. Template lines that no
sheet row answers stay unticked and unchanged, and prompt fields that no row answers become the single line
`not known`.

Run from anywhere:  uv run python <this file>
"""
import hashlib
import os
import re
import subprocess

PKG = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # <pkg>/artifacts/renderings/tools/
ROOT = subprocess.run(["git", "-C", PKG, "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
ART = f"{PKG}/artifacts"
OUT = f"{ART}/renderings"
SAMPLES_DIR = f"{ART}/samples"
BASE_COMMIT = "acc38359bd2cfb771bddab09a445ef3c9061fb70"
MARKER = "<!-- TEMPLATE TEXT BEGINS BELOW THIS LINE -->\n"

SAMPLES = {
    "pr951": dict(sheet="pr-951-facts.md", body="pr-951-body.md"),
    "small": dict(sheet="small-facts.md", body="small-body.md"),
    "large": dict(sheet="large-facts.md", body="large-body.md"),
}
VARIANT_FILES = {
    "variant-a": "variant-a-minimal.md",
    "variant-b": "variant-b-size-aware.md",
    "variant-c": "variant-c-reviewer-first.md",
}
ROW = re.compile(r"^\| (\d+\.\d+) \| (.*?) \| \[(SOURCE|NOT KNOWN)\] \|", re.M)


def load_rows(sample):
    txt = open(f"{SAMPLES_DIR}/{SAMPLES[sample]['sheet']}", encoding="utf-8").read()
    return {m.group(1): (m.group(2), m.group(3)) for m in ROW.finditer(txt)}


def incumbent_text():
    out = subprocess.run(
        ["git", "-C", ROOT, "show", f"{BASE_COMMIT}:.github/PULL_REQUEST_TEMPLATE.md"],
        capture_output=True, text=True, check=True,
    ).stdout
    assert out == open(f"{ROOT}/.github/PULL_REQUEST_TEMPLATE.md", encoding="utf-8").read()
    assert len(out.splitlines()) == 72
    return out


def variant_text(variant):
    txt = open(f"{ART}/variants/{VARIANT_FILES[variant]}", encoding="utf-8").read()
    assert txt.count(MARKER) == 1
    return txt.split(MARKER, 1)[1]


def sha12(variant):
    return hashlib.sha256(open(f"{ART}/variants/{VARIANT_FILES[variant]}", "rb").read()).hexdigest()[:12]


def once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


# ------------------------------------------------------------------ pieces: quotes of sheet rows
class Sheet:
    def __init__(self, sample):
        self.sample = sample
        self.rows = load_rows(sample)

    def ids(self, prefix):
        return sorted((i for i in self.rows if i.startswith(prefix)), key=lambda i: int(i.split(".")[1]))

    def q(self, rid, text=None):
        """A quote of row rid (the whole claim, or a given substring of it) followed by its mark."""
        claim, _tag = self.rows[rid]
        text = claim if text is None else text
        assert text in claim, (rid, text)
        return f"{text} [fact {rid}]"

    def whole(self, rid):
        return self.q(rid)

    def required(self):
        """Rows that every rendering of the sample must carry: claim holds not run or not known, or tag NOT KNOWN."""
        out = []
        for rid in sorted(self.rows, key=lambda i: tuple(int(x) for x in i.split("."))):
            claim, tag = self.rows[rid]
            if tag == "NOT KNOWN" or "not run" in claim.lower() or "not known" in claim.lower():
                out.append(rid)
        return out


def cut_not_run(claim):
    m = re.match(r"^Marked not run: (.*)$", claim)
    return m.group(1) if m else None


def testing_lines(sh):
    lines = []
    for rid in sh.ids("4."):
        claim, _ = sh.rows[rid]
        cut = cut_not_run(claim)
        if cut:
            lines.append("Not run: " + sh.q(rid, cut))
        else:
            lines.append(sh.whole(rid))
    return lines


def summary_rows(sh):
    return sh.ids("2.")


def changes_lines(sh):
    return ["- " + sh.whole(rid) for rid in sh.ids("3.")]


def notes_lines(sh):
    out = []
    for rid in sh.required():
        claim, tag = sh.rows[rid]
        if tag == "NOT KNOWN":
            out.append("Not known: " + sh.whole(rid))
    return out


def issue_lines(sh):
    lines = []
    sample = sh.sample
    if sample == "large":
        lines.append(f"Closes #1423 [fact 5.1] [fact 5.2]")
        assert "1423" in sh.rows["5.1"][0] and "1423" in sh.rows["5.2"][0]
    elif sample == "pr951":
        assert "376" in sh.rows["5.1"][0]
        lines.append("Refs #376 [fact 5.1]")
    else:
        assert "1407" in sh.rows["5.3"][0]
        lines.append("Refs #1407 [fact 5.3]")
    for rid in sh.ids("5."):
        claim, tag = sh.rows[rid]
        if tag == "SOURCE":
            lines.append(sh.whole(rid))
    return lines


def area_cells(sh, rid):
    claim, _ = sh.rows[rid]
    m = re.match(r"^The (?:area|folder) (\S+) has (.*)$", claim)
    if not m:
        return None
    area, rest = m.group(1), m.group(2)
    if ", with " in rest:
        files, changed = rest.rsplit(", with ", 1)
        return (sh.q(rid, area), sh.q(rid, files), sh.q(rid, changed))
    return (sh.q(rid, area), sh.q(rid, rest), "not known")


def area_rows(sh):
    rows = []
    for rid in sh.ids("3."):
        cells = area_cells(sh, rid)
        if cells:
            rows.append(cells)
    return rows


def verification_rows(sh, with_label):
    out = []
    for rid in sh.ids("4."):
        claim, _ = sh.rows[rid]
        cut = cut_not_run(claim)
        check = sh.q(rid, cut) if cut else sh.whole(rid)
        if cut:
            result, label = "not run", "UNVERIFIED"
        elif re.search(r"\b(passed|succeeded|ran|rechecked|resolve|clean|gave|report(?:s|ed)|checked)\b", claim):
            result, label = "ran", "INFERRED"
        else:
            result, label = ("not run", "UNVERIFIED") if with_label else ("not known", "not known")
        ev = f"[fact {rid}]"
        out.append((check, result, label, ev) if with_label else (check, result, ev))
    return out


def table(headers, rows):
    out = "| " + " | ".join(headers) + " |\n|" + "---|" * len(headers) + "\n"
    for r in rows:
        out += "| " + " | ".join(r) + " |\n"
    return out


def lines_of_difference(sh):
    claim, _ = sh.rows["1.4"]
    m = re.search(r"(\d+) additions, (\d+) deletions", claim)
    a, d = int(m.group(1)), int(m.group(2))
    return a, d, a + d


def skill_replacement(sh):
    s = sh.sample
    if s == "pr951":
        return sh.whole("3.1") + "\n\n" + sh.whole("4.9") + "\n"
    if s == "large":
        return sh.whole("3.1") + "\n"
    return None  # small: keep the template line and tag it


SMALL_SKILL_TAGS = " [fact 3.1] [fact 3.2] [fact 4.5]"
TICKS = {"pr951": {"CI/CD pipeline successful": "4.4"}}

SKILL_LINE = "Not applicable: this PR does not change a skill, command or agent.\n"
INC_COMMENTS = {
    "summary": "<!-- Briefly explain the purpose of this PR -->\n",
    "changes": "<!-- List the major changes -->\n-\n",
    "related": "<!-- Include related issue numbers, if any -->\nCloses #\n",
    "testing": "<!-- How to verify this PR works -->\n",
    "shots": "<!-- Attach screenshots if there are UI changes -->\n",
    "notes": "<!-- What you want to communicate to reviewers, background to technical decisions, etc. -->\n",
}
SUM_A = "<!-- One sentence on what this PR changes and why, then what a reviewer should look at first -->\n"
REL_A = "<!-- Include related issue numbers, if any: Closes #N only when this PR finishes the issue, Refs #N when work remains -->\nCloses #\nRefs #\n"
TEST_A = '<!-- What ran, what did not run and why: write "not run" with the reason, never leave it blank -->\n'


def apply_ticks(text, sh):
    out = []
    for line in text.split("\n"):
        for prefix, rid in TICKS.get(sh.sample, {}).items():
            if line.startswith("- [ ] " + prefix):
                line = "- [x] " + line[6:] + f" [fact {rid}]"
        out.append(line)
    return "\n".join(out)


def common_fill(t, sh, summary_comment, summary_text, related_old, testing_old):
    t = once(t, summary_comment, summary_text)
    t = once(t, "<!-- List the major changes -->\n-\n", "\n".join(changes_lines(sh)) + "\n")
    t = once(t, related_old, "\n".join(issue_lines(sh)) + "\n")
    rep = skill_replacement(sh)
    if rep is None:
        t = once(t, SKILL_LINE, SKILL_LINE.rstrip("\n") + SMALL_SKILL_TAGS + "\n")
    else:
        t = once(t, SKILL_LINE, rep)
    if testing_old:
        t = once(t, testing_old, "\n\n".join(testing_lines(sh)) + "\n")
    t = once(t, INC_COMMENTS["shots"], "not known\n")
    t = once(t, INC_COMMENTS["notes"], "\n\n".join(notes_lines(sh)) + "\n")
    return apply_ticks(t, sh)


def render_incumbent(sh, tmpl):
    first = summary_rows(sh)
    text = "\n\n".join(sh.whole(r) for r in first)
    return common_fill(tmpl, sh, INC_COMMENTS["summary"], text + "\n", INC_COMMENTS["related"], INC_COMMENTS["testing"])


def scope_block(sh):
    rows = summary_rows(sh)
    return sh.whole(rows[0]) + "\n\nLook at first: not known\n" + "".join("\n" + sh.whole(r) + "\n" for r in rows[1:])


def render_a(sh, tmpl):
    return common_fill(tmpl, sh, SUM_A, scope_block(sh), REL_A, TEST_A)


def render_b(sh, tmpl):
    a, d, total = lines_of_difference(sh)
    small = total < 180
    arith = f"{a} + {d} = {total} lines of difference [fact 1.4]"
    s0, s1 = tmpl.index("## Size path\n"), tmpl.index("## Summary\n")
    boxes_small = "- [{}] Small path (fewer than 180 lines of difference): fill Summary, Changes, Related Issues, Testing Methods and the Checklist."
    boxes_exp = "- [{}] Expanded path (180 lines or more): fill the same sections and also the four sections under Expanded path only."
    if small:
        boxes = boxes_small.format("x") + " " + arith + "\n" + boxes_exp.format(" ") + "\n"
    else:
        boxes = boxes_small.format(" ") + "\n" + boxes_exp.format("x") + " " + arith + "\n"
    t = tmpl[:s0] + "## Size path\n\n" + boxes + "\n" + tmpl[s1:]
    e0, e1 = t.index("## Expanded path only\n"), t.index("## Skill, command or agent changes (not available yet)\n")
    if small:
        expanded = ""
    else:
        expanded = (
            "## Expanded path only\n\n### Change map by area\n\n"
            + table(["Area", "Files or directories", "What changed"], area_rows(sh))
            + "\n### Risk\n\nnot known\n\n### Rollout or rollback\n\nnot known\n\n### Verification matrix\n\n"
            + table(["Check", "Result", "Evidence or reason"], verification_rows(sh, False))
            + "\n"
        )
    t = t[:e0] + expanded + t[e1:]
    return common_fill(t, sh, SUM_A, scope_block(sh), REL_A, TEST_A)


def render_c(sh, tmpl):
    rows = summary_rows(sh)
    t = once(tmpl, "<!-- What this PR changes and why, in one line -->\n", sh.whole(rows[0]) + "\n")
    t = once(t, "<!-- The file or area a reviewer should open first, and why -->\n", "not known\n")
    t = once(
        t,
        "<!-- One row per area, meaning the first folder of a path, with the files or directories touched -->\n| Area | Files or directories | What changed |\n|---|---|---|\n| | | |\n",
        table(["Area", "Files or directories", "What changed"], area_rows(sh)),
    )
    old = [l for l in t.split("\n") if l.startswith("<!-- One row per check. Result is `ran`")][0]
    old += "\n| Check | Result | Label | Evidence or reason |\n|---|---|---|---|\n| | | | |\n"
    t = once(t, old, table(["Check", "Result", "Label", "Evidence or reason"], verification_rows(sh, True)))
    t = once(t, REL_A, "\n".join(issue_lines(sh)) + "\n")
    t = once(t, "<!-- List the major changes -->\n-\n", "\n".join(changes_lines(sh)) + "\n")
    rep = skill_replacement(sh)
    t = once(t, SKILL_LINE, (SKILL_LINE.rstrip("\n") + SMALL_SKILL_TAGS + "\n") if rep is None else rep)
    t = once(t, INC_COMMENTS["shots"], "not known\n")
    extra = "".join(sh.whole(r) + "\n\n" for r in rows[1:])
    t = once(t, INC_COMMENTS["notes"], extra + "\n\n".join(notes_lines(sh)) + "\n")
    return apply_ticks(t, sh)


RENDER = {"incumbent": render_incumbent, "variant-a": render_a, "variant-b": render_b, "variant-c": render_c}


def header(sample, variant, sh):
    rid2 = sh.rows["1.2"][0]
    fetched, updated = re.findall(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", rid2)[:2]
    sha = re.search(r"\b[0-9a-f]{40}\b", sh.rows["1.3"][0]).group(0)
    version = (
        f"the incumbent template at repository commit {BASE_COMMIT}" if variant == "incumbent"
        else f"./artifacts/variants/{VARIANT_FILES[variant]}, file sha256 starting {sha12(variant)}"
    )
    return (
        f"Rendering of sample {sample} with variant {variant} (version: {version}; facts from ./artifacts/samples/{SAMPLES[sample]['sheet']}; "
        f"body fetched {fetched} [fact 1.2], last updated {updated} [fact 1.2], head commit {sha} [fact 1.3])\n"
    )


def main():
    os.makedirs(OUT, exist_ok=True)
    inc = incumbent_text()
    templates = {"incumbent": inc}
    for v in VARIANT_FILES:
        templates[v] = variant_text(v)
    for sample in SAMPLES:
        sh = Sheet(sample)
        for variant, fn in RENDER.items():
            body = fn(sh, templates[variant])
            req = sh.required()
            missing = [r for r in req if f"[fact {r}]" not in body]
            if missing:  # a required row that no section placed goes to the end of the notes
                body = body.rstrip("\n") + "\n\n" + "\n\n".join(
                    ("Not known: " if sh.rows[r][1] == "NOT KNOWN" else "") + sh.whole(r) for r in missing
                ) + "\n"
            with open(f"{OUT}/{sample}-{variant}.md", "w", encoding="utf-8") as fh:
                fh.write(header(sample, variant, sh) + "\n---\n\n" + body)
            print(f"{sample}-{variant}.md", len(body.splitlines()), "body lines")
    write_as_merged()


def write_as_merged():
    """The PR 951 as-merged reference (byte copy) and the difference note, both built from the sheet and the files."""
    src = f"{SAMPLES_DIR}/pr-951-body.md"
    data = open(src, "rb").read()
    open(f"{OUT}/pr951-as-merged-reference.md", "wb").write(data)
    sh = Sheet("pr951")
    sheet_txt = open(f"{SAMPLES_DIR}/pr-951-facts.md", encoding="utf-8").read()
    cited = set()
    for m in re.finditer(r"pr-951-body\.md:(\d+)(?: to `?\./artifacts/samples/pr-951-body\.md:(\d+))?", sheet_txt):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        cited.update(range(a, b + 1))
    body_lines = data.decode("utf-8").split("\n")
    nonblank = [i + 1 for i, l in enumerate(body_lines) if l.strip()]
    carried = [i for i in nonblank if i in cited]
    omitted = [i for i in nonblank if i not in cited]
    rendering = open(f"{OUT}/pr951-incumbent.md", encoding="utf-8").read().split("\n", 4)[4]
    rendering_lines = {l for l in rendering.split("\n") if l.strip()}
    omitted_absent = [i for i in omitted if body_lines[i - 1] not in rendering_lines]
    omitted_repeated = [i for i in omitted if body_lines[i - 1] in rendering_lines]
    asm = data.decode("utf-8")
    r_lines = {l for l in rendering.split("\n") if l.strip()}
    a_lines = {l for l in asm.split("\n") if l.strip()}
    heads_a = [l for l in asm.split("\n") if l.startswith("#")]
    heads_r = [l for l in rendering.split("\n") if l.startswith("#")]
    box = re.compile(r"^- \[[ x]\]")
    boxes_a = [l for l in asm.split("\n") if box.match(l)]
    boxes_r = [l for l in rendering.split("\n") if box.match(l)]
    rows = [
        ("1.1", "The as-merged reference `./artifacts/renderings/pr951-as-merged-reference.md` is a byte copy of `./artifacts/samples/pr-951-body.md`, and the fetch time, the update time and the head commit of that body are in rows 1.2 and 1.3 of the sheet", "SOURCE",
         "`./artifacts/samples/pr-951-facts.md:8` and `./artifacts/samples/pr-951-facts.md:9`"),
        ("1.2", f"The body has {len(nonblank)} non-blank lines and {len(carried)} of them are cited by at least one row of the fact sheet", "MEASURED",
         "the line numbers after `pr-951-body.md:` in the Evidence column of `./artifacts/samples/pr-951-facts.md`, counted by `./artifacts/renderings/tools/render.py`"),
        ("1.3", f"The body lines that no fact-sheet row cites and that do not appear word for word in the rendering are lines {', '.join(map(str, omitted_absent))}", "MEASURED",
         "the same count as row 1.2, each such line searched in the rendering without its header"),
        ("1.4", f"The body lines that no fact-sheet row cites but that the rendering repeats word for word, because they are lines of the template, are lines {', '.join(map(str, omitted_repeated))}", "MEASURED",
         "the same count as row 1.2, each such line searched in the rendering without its header"),
        ("1.5", f"The as-merged body has {len(heads_a)} headings and the incumbent rendering has {len(heads_r)} headings, and the rendering has the four group headings of the Checklist that the body lacks", "MEASURED",
         "`grep -c '^#'` over each text, the rendering without its header"),
        ("1.6", f"The as-merged body has {len(boxes_a)} checkbox lines with {sum(1 for l in boxes_a if l.startswith('- [x]'))} ticked, and the incumbent rendering has {len(boxes_r)} checkbox lines with {sum(1 for l in boxes_r if l.startswith('- [x]'))} ticked", "MEASURED",
         "`grep -cE '^- \\[[ x]\\]'` and `grep -cE '^- \\[x\\]'` over each text"),
        ("1.7", f"{len(a_lines & r_lines)} distinct non-blank lines are identical in the body and in the rendering, {len(a_lines - r_lines)} distinct non-blank lines of the body are absent from the rendering, and {len(r_lines - a_lines)} distinct non-blank lines of the rendering are absent from the body", "MEASURED",
         "a set comparison of the distinct non-blank lines of the two texts, run by `./artifacts/renderings/tools/render.py`"),
        ("1.8", f"The as-merged body has {len(asm.split())} words and the rendering has {len(rendering.split())} words", "MEASURED",
         "a word count of each text split on white space, the rendering without its header"),
        ("1.9", "The rendering loses the body lines of row 1.3, and it gains the template shape with the unticked checklist lines and the inline row marks, because a rendering may use only the fact sheet", "JUDGMENT",
         "rows 1.2 to 1.8"),
    ]
    note = "# Pull request 951: incumbent rendering compared with the as-merged body (issue 961, Task 8)\n\n## 1 How the incumbent rendering differs from the as-merged body\n\n| # | Claim | Tag | Evidence |\n|---|---|---|---|\n"
    for rid, claim, tag, ev in rows:
        note += f"| {rid} | {claim} | [{tag}] | {ev} |\n"
    open(f"{OUT}/pr951-incumbent-vs-as-merged.md", "w", encoding="utf-8").write(note)
    print("as-merged reference and difference note written")


if __name__ == "__main__":
    main()
