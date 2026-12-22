"""Validator for the twelve renderings, the as-merged reference and the difference note (issue 961, Task 8, attempt 3).

Independent of render.py: it re-parses the fact sheets and the templates, matches each rendering with its template text
line by line, and fails on any filled line that is not made only of quotes of its cited fact-sheet rows plus a short
list of connecting words. `--selftest` injects known defects into one rendering in memory and must catch every one.

Run:  uv run python <this file> [--selftest]
"""
import hashlib
import os
import re
import subprocess
import sys

PKG = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # <pkg>/artifacts/renderings/tools/
ROOT = subprocess.run(["git", "-C", PKG, "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
ART = f"{PKG}/artifacts"
REND = f"{ART}/renderings"
SAMP = f"{ART}/samples"
BASE = "acc38359bd2cfb771bddab09a445ef3c9061fb70"
MARKER = "<!-- TEMPLATE TEXT BEGINS BELOW THIS LINE -->\n"
SHEETS = {"pr951": "pr-951-facts.md", "small": "small-facts.md", "large": "large-facts.md"}
VFILES = {"variant-a": "variant-a-minimal.md", "variant-b": "variant-b-size-aware.md", "variant-c": "variant-c-reviewer-first.md"}
VARIANTS = ["incumbent", "variant-a", "variant-b", "variant-c"]
ROWRE = re.compile(r"^\| (\d+\.\d+) \| (.*?) \| \[(SOURCE|NOT KNOWN)\] \|", re.M)
TAG = re.compile(r" \[fact (\d+\.\d+)\]")
WORDS = {"ran", "not run", "not known", "INFERRED", "UNVERIFIED", "VERIFIED"}
LABELS = ["Ran: ", "Not run: ", "Not known: ", "Look at first: "]
LC_WORDS = ["LC- row", "`works`", "`not run`", "issue #N", "`not applicable`", "evidence"]
RH_WORDS = ["read-only", "real host", "output pasted", "not applicable"]


def sheet_rows(sample):
    txt = open(f"{SAMP}/{SHEETS[sample]}", encoding="utf-8").read()
    return {m.group(1): (m.group(2), m.group(3)) for m in ROWRE.finditer(txt)}


def template_text(variant):
    if variant == "incumbent":
        return subprocess.run(["git", "-C", ROOT, "show", f"{BASE}:.github/PULL_REQUEST_TEMPLATE.md"], capture_output=True, text=True, check=True).stdout
    txt = open(f"{ART}/variants/{VFILES[variant]}", encoding="utf-8").read()
    assert txt.count(MARKER) == 1
    return txt.split(MARKER, 1)[1]


def norm(s):
    s = s.replace("`", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s[:-1] if s.endswith(".") else s


def in_claim(piece, claim):
    p, c = norm(piece), norm(claim)
    if not p:
        return False
    if p in c:
        return True
    swapped = (p[0].swapcase() + p[1:])
    return swapped in c


def required_rows(rows):
    out = []
    for rid, (claim, tag) in rows.items():
        if tag == "NOT KNOWN" or "not run" in claim.lower() or "not known" in claim.lower():
            out.append(rid)
    return out


def check_text(t, rows, errs, where):
    """t is one filled text (a line or a table cell)."""
    t = t.strip()
    if t in WORDS:
        return
    if re.fullmatch(r"(\[fact \d+\.\d+\] ?)+", t):  # an evidence cell that holds only marks
        for rid in re.findall(r"\[fact (\d+\.\d+)\]", t):
            if rid not in rows:
                errs.append(f"{where}: unknown row {rid}")
        return
    m = re.fullmatch(r"Closes #(\d+) \[fact (\d+\.\d+)\] \[fact (\d+\.\d+)\]", t)
    if m:
        for rid in (m.group(2), m.group(3)):
            if rid not in rows or m.group(1) not in rows[rid][0]:
                errs.append(f"{where}: closing number {m.group(1)} not in row {rid}: {t}")
        return
    m = re.fullmatch(r"Refs #(\d+) \[fact (\d+\.\d+)\]", t)
    if m:
        rid = m.group(2)
        if rid not in rows or m.group(1) not in rows[rid][0]:
            errs.append(f"{where}: reference number {m.group(1)} not in row {rid}: {t}")
        return
    if t.startswith("- "):
        t = t[2:]
    label = ""
    for lab in LABELS:
        if t.startswith(lab):
            label, t = lab, t[len(lab):]
            break
    if t == "not known":
        return
    parts = TAG.split(t)
    # parts = [text0, id0, text1, id1, ..., tail]
    if len(parts) < 3 or parts[-1].strip() != "":
        errs.append(f"{where}: filled text without a final [fact N.M] mark: {t[:90]}")
        return
    pieces = parts[0:-1:2]
    ids = parts[1::2]
    if len(ids) == 1:
        rid = ids[0]
        if rid not in rows:
            errs.append(f"{where}: unknown row {rid}")
            return
        claim, tag = rows[rid]
        if not in_claim(pieces[0], claim):
            errs.append(f"{where}: text is not a quote of row {rid}: {pieces[0][:110]}")
        if label == "Not known: " and tag != "NOT KNOWN":
            errs.append(f"{where}: Not known label on a row tagged {tag}: {rid}")
        if label == "Not run: " and "Marked not run:" not in claim:
            errs.append(f"{where}: Not run label on a row that is not a not-run row: {rid}")
    else:
        # several marks on one line are only allowed with empty text between them (a template line plus marks)
        if any(p.strip() for p in pieces[1:]):
            errs.append(f"{where}: more than one quote on a line: {t[:90]}")


def check_table_row(line, rows, errs, where, variant_c_verification):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    for c in cells:
        check_text(c, rows, errs, where)
    if variant_c_verification:
        check, result, label, ev = cells[:4]
        m = TAG.search(check)
        if not m:
            errs.append(f"{where}: verification row without a mark")
            return
        claim = rows[m.group(1)][0]
        if "Marked not run:" in claim:
            want = ("not run", "UNVERIFIED")
        elif re.search(r"\b(passed|succeeded|ran|rechecked|resolve|clean|gave|report(?:s|ed)|checked)\b", claim):
            want = ("ran", "INFERRED")
        else:
            want = ("not run", "UNVERIFIED")
        if (result, label) != want:
            errs.append(f"{where}: result and label {result}/{label} do not follow the rule {want}")


def validate_text(text, sample, variant, name):
    errs = []
    rows = sheet_rows(sample)
    lines = text.split("\n")
    head = lines[0]
    # header
    m = re.fullmatch(
        r"Rendering of sample (\w+) with variant ([\w-]+) \(version: (.*?); facts from \./artifacts/samples/(\S+?); body fetched (\S+) \[fact 1\.2\], last updated (\S+) \[fact 1\.2\], head commit ([0-9a-f]{40}) \[fact 1\.3\]\)",
        head,
    )
    if not m:
        errs.append(f"{name}: header line does not match the pattern")
    else:
        hs, hv, hver, hsheet, hfetch, hupd, hsha = m.groups()
        if (hs, hv, hsheet) != (sample, variant, SHEETS[sample]):
            errs.append(f"{name}: header names {hs}/{hv}/{hsheet}")
        ts = re.findall(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", rows["1.2"][0])
        sha = re.search(r"\b[0-9a-f]{40}\b", rows["1.3"][0]).group(0)
        if (hfetch, hupd) != (ts[0], ts[1]) or hsha != sha:
            errs.append(f"{name}: header values differ from rows 1.2 and 1.3")
        if variant == "incumbent":
            if hver != f"the incumbent template at repository commit {BASE}":
                errs.append(f"{name}: header version wrong")
        else:
            h = hashlib.sha256(open(f"{ART}/variants/{VFILES[variant]}", "rb").read()).hexdigest()[:12]
            if hver != f"./artifacts/variants/{VFILES[variant]}, file sha256 starting {h}":
                errs.append(f"{name}: header version wrong")
    if lines[1:4] != ["", "---", ""]:
        errs.append(f"{name}: lines 2 to 4 are not blank, rule, blank")
    body = lines[4:]
    tmpl = template_text(variant)
    tset = set(tmpl.split("\n"))
    in_table_c = False
    for i, line in enumerate(body, start=5):
        where = f"{name}:{i}"
        if not line.strip():
            continue
        if "<!--" in line:
            errs.append(f"{where}: a prompt comment is left")
        probe = re.sub(r"^- \[x\]", "- [ ]", line)
        stripped = TAG.sub("", probe).rstrip()
        has_tag = bool(TAG.search(line))
        if probe in tset:
            if line.startswith("- [x]"):
                errs.append(f"{where}: ticked template line without a mark")
            continue
        if has_tag and stripped in tset:
            continue  # a template line followed only by marks
        if line.startswith("- [x] ") and not has_tag:
            errs.append(f"{where}: ticked line without a mark")
            continue
        if line.startswith("- [x]") and has_tag and stripped not in tset:
            m2 = re.fullmatch(r"(- \[x\] .*?) (\d+) \+ (\d+) = (\d+) lines of difference \[fact 1\.4\]", line)
            if not m2:
                errs.append(f"{where}: ticked line is not a template line plus marks: {line[:90]}")
                continue
            base_line = re.sub(r"^- \[x\]", "- [ ]", m2.group(1))
            if base_line not in tset:
                errs.append(f"{where}: path box text is not a template line")
            a, d = re.search(r"(\d+) additions, (\d+) deletions", rows["1.4"][0]).groups()
            if (m2.group(2), m2.group(3), m2.group(4)) != (a, d, str(int(a) + int(d))):
                errs.append(f"{where}: arithmetic differs from row 1.4")
            continue
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            vc = variant == "variant-c" and len(cells) == 4 and any("[fact" in c for c in cells)
            check_table_row(line, rows, errs, where, vc)
            continue
        check_text(line, rows, errs, where)
    btxt = "\n".join(body)
    # coverage
    for rid in required_rows(rows):
        if f"[fact {rid}]" not in btxt:
            errs.append(f"{name}: required row {rid} is missing")
    # closing keyword
    closes = [l for l in body if "Closes" in l]
    if sample == "large":
        if not closes or any("[fact 5.1]" not in l and "[fact 5.2]" not in l for l in closes):
            errs.append(f"{name}: closing keyword missing or not tied to rows 5.1 or 5.2")
    elif closes:
        errs.append(f"{name}: closing keyword in a sample whose sheet does not say the work finished the issue")
    # required words and the base phrase
    if len(re.findall(r"rebased onto `origin/", btxt)) != 1:
        errs.append(f"{name}: base-branch phrase is not exactly once")
    lc = [l for l in body if re.match(r"- \[[ x]\] Launch contexts:", l)]
    rh = [l for l in body if re.match(r"- \[[ x]\] Any changed command that reads live Orca or ledger data", l)]
    if len(lc) != 1 or any(w not in lc[0] for w in LC_WORDS):
        errs.append(f"{name}: launch-contexts line")
    if len(rh) != 1 or any(w not in rh[0] for w in RH_WORDS):
        errs.append(f"{name}: real-host line")
    for g in ("### Git Workflow", "### Code Quality", "### Security", "### Documentation"):
        if g not in body:
            errs.append(f"{name}: checklist group {g} missing")
    if variant == "variant-b":
        a, d = re.search(r"(\d+) additions, (\d+) deletions", rows["1.4"][0]).groups()
        total = int(a) + int(d)
        ticked = [l for l in body if l.startswith("- [x] ") and ("Small path" in l or "Expanded path" in l)]
        want = "Small path" if total < 180 else "Expanded path"
        if len(ticked) != 1 or want not in ticked[0]:
            errs.append(f"{name}: wrong or missing path box for {total} lines")
        has_exp = "## Expanded path only" in body
        if has_exp != (total >= 180):
            errs.append(f"{name}: expanded section presence is wrong for {total} lines")
    return errs


def check_notes(path, name, sources):
    """Mode for the difference note and the README: every row has a valid tag, evidence, and a JUDGMENT row cites rows only."""
    errs = []
    txt = open(path, encoding="utf-8").read()
    rows = re.findall(r"^\| (\d+\.\d+) \| (.*?) \| \[(MEASURED|JUDGMENT|SOURCE|NOT KNOWN)\] \| (.*) \|$", txt, re.M)
    if not rows:
        errs.append(f"{name}: no rows")
    ids = [r[0] for r in rows]
    if len(ids) != len(set(ids)):
        errs.append(f"{name}: duplicate row ids")
    for rid, claim, tag, ev in rows:
        if not ev.strip():
            errs.append(f"{name} {rid}: empty evidence")
        if tag == "JUDGMENT" and not re.fullmatch(r"rows? [\d., and to]+", ev.strip()):
            errs.append(f"{name} {rid}: a judgment row cites something other than rows of the note")
        if tag == "MEASURED" and re.search(r"\b(better|worse|should|good|bad)\b", claim):
            errs.append(f"{name} {rid}: a measured row holds a judgment word")
        if tag == "SOURCE":
            for q in re.findall(r"`([^`]+)`", claim):
                if len(q) > 20 and not q.startswith("./") and not any(q in s for s in sources):
                    errs.append(f"{name} {rid}: quoted text not found in a source: {q[:60]}")
    return errs


def run_all():
    errs = []
    n = 0
    for sample in SHEETS:
        for variant in VARIANTS:
            name = f"{sample}-{variant}.md"
            p = f"{REND}/{name}"
            if not os.path.isfile(p):
                errs.append(f"{name}: missing")
                continue
            n += 1
            errs += validate_text(open(p, encoding="utf-8").read(), sample, variant, name)
    # reference copy
    if open(f"{REND}/pr951-as-merged-reference.md", "rb").read() != open(f"{SAMP}/pr-951-body.md", "rb").read():
        errs.append("pr951-as-merged-reference.md is not a byte copy of pr-951-body.md")
    # the four PR 951 headers carry row 1.2
    for variant in VARIANTS:
        first = open(f"{REND}/pr951-{variant}.md", encoding="utf-8").read().split("\n", 1)[0]
        if "[fact 1.2]" not in first:
            errs.append(f"pr951-{variant}.md: header without row 1.2")
    plan = open(f"{PKG}/TASK-WF-planTheResearchI-20261217-062949.md", encoding="utf-8").read()
    errs += check_notes(f"{REND}/pr951-incumbent-vs-as-merged.md", "pr951-incumbent-vs-as-merged.md", [open(f"{SAMP}/pr-951-facts.md").read()])
    readme = f"{REND}/README.md"
    if os.path.isfile(readme):
        errs += check_notes(readme, "README.md", [plan])
    return n, errs


def selftest():
    sample, variant = "large", "variant-a"
    name = f"{sample}-{variant}.md"
    good = open(f"{REND}/{name}", encoding="utf-8").read()
    assert not validate_text(good, sample, variant, name), "the unmodified rendering must pass"
    lines = good.split("\n")

    def first_idx(prefix):
        return next(i for i, l in enumerate(lines) if l.startswith(prefix))

    cases = []
    i = first_idx("The body closes issue")
    m = lines[:]
    m[i] = lines[i].replace(" [fact", "; this is an explicitly authorized existing bug-fix PR [fact", 1)
    cases.append(("an added clause from the raw body", "\n".join(m)))
    m = lines[:]
    j = next(k for k, l in enumerate(lines) if "594 additions" in l)
    m[j] = lines[j].replace("594 additions", "595 additions")
    cases.append(("a changed number", "\n".join(m)))
    m = lines[:]
    m.insert(i, "Not applicable: protocol and CLI changes only.")
    cases.append(("an untagged filled line", "\n".join(m)))
    m = lines[:]
    c = first_idx("Closes #1423")
    m[c] = lines[c].replace("1423", "1424")
    cases.append(("a closing number that no row holds", "\n".join(m)))
    m = lines[:]
    t = first_idx("- [ ] Follows existing code")
    m[t] = lines[t].replace("- [ ]", "- [x]")
    cases.append(("a ticked line without a mark", "\n".join(m)))
    m = lines[:]
    m[i] = lines[i].replace(" [fact 5.1]", " (needs separate authorization) [fact 5.1]")
    cases.append(("a clause after the quote", "\n".join(m)))
    m = lines[:]
    s = first_idx("not known")
    m.insert(s, "per-file: 773 lines [fact 3.1]")
    cases.append(("a per-file number outside its row", "\n".join(m)))
    # the same defect in a PR 951 rendering: a closing keyword
    p951 = open(f"{REND}/pr951-incumbent.md", encoding="utf-8").read().replace("Refs #376 [fact 5.1]", "Closes #376 [fact 5.1] [fact 5.2]")
    cases.append(("a closing keyword in a sample whose sheet says the issue is not finished", ("pr951", "incumbent", p951)))
    # a variant C verification row carrying a bare not known result: the strict rule must reject it
    vc = open(f"{REND}/large-variant-c.md", encoding="utf-8").read().split("\n")
    r = next(k for k, l in enumerate(vc) if "| not run | UNVERIFIED |" in l)
    vc[r] = vc[r].replace("| not run | UNVERIFIED |", "| not known | not known |", 1)
    cases.append(("a variant C verification row with a bare not known result", ("large", "variant-c", "\n".join(vc))))
    bad = 0
    for label, payload in cases:
        if isinstance(payload, tuple):
            s_, v_, txt = payload
            e = validate_text(txt, s_, v_, f"{s_}-{v_}.md")
        else:
            e = validate_text(payload, sample, variant, name)
        status = "CAUGHT" if e else "MISSED"
        if not e:
            bad += 1
        print(f"selftest {status}: {label}" + (f" ({e[0][:80]})" if e else ""))
    return bad


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        missed = selftest()
        print("SELFTEST", "FAILED" if missed else "OK", f"missed={missed}")
        sys.exit(1 if missed else 0)
    n, errs = run_all()
    for e in errs:
        print("FAIL", e)
    print(f"checked {n} renderings plus the reference and the notes;", "FAILURES:", len(errs))
    sys.exit(1 if errs else 0)
