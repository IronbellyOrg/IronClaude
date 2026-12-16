"""Classify every difference between the published folder and the rebuilt folder (Task 12).
usage (from the planning folder): uv run --no-project python <this> <published folder> <rebuilt folder>
Classes: owner change, E4 removal, moved to Iteration 5, README sentence, lane or count change, build stamp only, id renumbered with the same owner,
feature file added, epic goal sentence reworded. Method: files are paired (story files by name, feature files by their title because the feature
numbers moved, WORK-MAP.md and the epic files by story block, epic preambles and README by line set). Each pair is normalised step by step; a class is
credited when a step makes the two sides closer. Lines that still differ are classified by the issue keys they name (a key of the five stories that went to
Iteration 5, a key whose owner changed), by a William sentence that was reworded (a removed line that names William and a near copy of it on the other side),
or by their shape (lane row, count, heading number). A line that fits nothing is printed as UNEXPLAINED and has to be read by a person."""
import difflib, json, re, sys, collections
from pathlib import Path
pub, new = Path(sys.argv[1]), Path(sys.argv[2])
FIVE = {869, 971, 993, 994, 995}
oldj = json.loads((pub / "stories.json").read_text()); newj = json.loads((new / "stories.json").read_text())
oo = {s["key"]: s["owner"] for s in oldj}; nn = {s["key"]: s["owner"] for s in newj}
MOVED = {k for k in nn if k in oo and oo[k] != nn[k]}
label2key = {}
for s in oldj + newj:
    label2key[(f"#{s['num']}" if s["short"] == "IronClaude" else f"{s['short']}#{s['num']}")] = s["key"]
    if s["short"] == "IronClaude": label2key[f"IronClaude#{s['num']}"] = s["key"]
def first_key(line):
    m = re.search(r"\(key (\d+)\)", line)
    if m: return int(m.group(1))
    m = re.search(r"\[((?:[A-Za-z0-9-]+)?#\d+)\]", line)
    return label2key.get(m.group(1)) if m else None
def keys_in(l):
    ks = {int(x) for x in re.findall(r"(?<![\w-])#(\d+)", l)} | {int(x) for x in re.findall(r"\(key (\d+)\)", l)} | {int(x) for x in re.findall(r"stories/(\d+)\.md", l)}
    for m in re.finditer(r"([A-Za-z0-9-]+)#(\d+)", l):
        k = label2key.get(f"{m.group(1)}#{m.group(2)}")
        if k: ks.add(k)
    for m in re.finditer(r"stories/([a-z0-9-]+)-(\d+)\.md", l):
        for lab, k in label2key.items():
            if lab.lower() == f"{m.group(1)}#{m.group(2)}": ks.add(k)
    return ks
# a step either drops lines (keep returns False) or rewrites one
STEPS = [
    ("build stamp only", lambda l: re.sub(r"^(Generated|Built) \w{3} \d+ \w{3}( \d{4})? \d\d:\d\d Central", "STAMP", l)),
    ("README sentence", lambda l: None if "on 4 Dec Leandro left the project" in l else l),
    ("epic goal sentence reworded", lambda l: "GOAL" if re.match(r"^(Epic E\d \((Ryan|Clay|William)\)): |^\*\*Goal:\*\* |^\| EPIC \| X \| ", l) else l),
    ("owner change", lambda l: re.sub(r"(?<=\w): X:", ":", re.sub(r"(?<=\w) \(X\)(?= )", "", re.sub(r"\b(Ryan|Clay|William|ironbelly|clayphi|swill-ib)\b", "X", l)))),
    ("moved to Iteration 5", lambda l: l.replace("(X, Later)", "(X, Iteration 4)") if keys_in(l) & FIVE else l),
    ("id renumbered with the same owner", lambda l: re.sub(r"\bE\d\b", "EPIC", re.sub(r"E\d-L\d+", "LANE", re.sub(r"E\d-F\d+(-S\d+)?", "ID", l)))),
    ("lane or count change", lambda l: re.sub(r"\b\d+ (stories|issues|lanes)\b", r"N \1", re.sub(r"(\|\s*)\d+(\s*\|)", r"\1N\2", re.sub(r"^### \d+\. ", "### N. ", re.sub(r"story \d+ of \d+", "story N of M", re.sub(r"number \d+ in the epic's order", "number N in the epic's order", l)))))),
]
def ndiff(a, b): return sum(max(i2 - i1, j2 - j1) for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t != "equal")
def shape(l):
    if not l.strip(): return "blank line"
    if l == "## EPIC: X": return "E4 removal"
    if l == "GOAL": return "epic goal sentence reworded"
    if re.search(r"LANE|\| N \||N stor|\blanes?\b", l) or re.match(r"\| (ID|EPIC|N)\b", l) or re.match(r"### N\. ", l): return "lane or count change"
    if re.search(r"Feature ID|^## ID|\(ID\.md\)|\bID:", l): return "id renumbered with the same owner"
    return None
def compare(a0, b0, base_key=None):
    """-> (set of classes, list of unexplained lines)"""
    A = [(l, l) for l in a0]; B = [(l, l) for l in b0]      # (raw, normalised)
    cls = set(); cur = ndiff([x[1] for x in A], [x[1] for x in B]); un = []
    for name, fn in STEPS:
        A = [(r, fn(n)) for r, n in A]; B = [(r, fn(n)) for r, n in B]
        A = [(r, n) for r, n in A if n is not None]; B = [(r, n) for r, n in B if n is not None]
        d = ndiff([x[1] for x in A], [x[1] for x in B])
        if d < cur: cls.add(name)
        cur = d
    if cur:
        ra = collections.defaultdict(list); rb = collections.defaultdict(list)
        for r, n in A: ra[n].append(r)
        for r, n in B: rb[n].append(r)
        ca, cb = collections.Counter(n for _, n in A), collections.Counter(n for _, n in B)
        olds = [(n, ra[n][0]) for n in (ca - cb).elements()]; news = [(n, rb[n][0]) for n in (cb - ca).elements()]
        for side, items, other in (("old", olds, news), ("new", news, olds)):
            for n, raw in items:
                c = shape(n)
                if c: cls.add(c); continue
                ks = keys_in(raw)
                if base_key in FIVE or ks & FIVE: cls.add("moved to Iteration 5"); continue
                if base_key in MOVED or ks & MOVED: cls.add("owner change"); continue
                # a sentence that named William and was reworded: this line, or a near copy on the other side, names William or swill-ib
                near = max((difflib.SequenceMatcher(None, n, o).quick_ratio() for o, _ in other), default=0)
                if near >= 0.8 and (re.search(r"William|swill-ib", raw) or any(re.search(r"William|swill-ib", orw) for o, orw in other if difflib.SequenceMatcher(None, n, o).quick_ratio() >= 0.8)):
                    cls.add("owner change"); continue
                un.append(raw[:240])
    return cls, un
def blocks(path_list, rx):
    out = {}; pre = {}
    for p in path_list:
        cur = None; pre[p.name] = []
        for l in p.read_text().splitlines():
            if rx.match(l):
                cur = first_key(l); out.setdefault(cur, []); out[cur].append(l); continue
            (out[cur] if cur is not None else pre[p.name]).append(l)
    return out, pre
def title(p): return re.sub(r"^# Feature E\d-F\d+: ?", "", p.read_text().splitlines()[0])
pf = {p.relative_to(pub) for p in pub.rglob("*") if p.is_file()}; nf = {p.relative_to(new) for p in new.rglob("*") if p.is_file()}
res = {}; unexplained = []
def record(name, cls, un):
    res[name] = sorted(cls); unexplained.extend((name, u) for u in un)
for rel in sorted(pf & nf):                                                     # story files and README
    if (rel.suffix == ".md" and rel.parts[0] == "stories") or rel.name == "README.md":
        a = (pub / rel).read_text().splitlines(); b = (new / rel).read_text().splitlines()
        if a != b:
            key = next((s["key"] for s in newj + oldj if rel.parts[0] == "stories" and s["file"] == rel.name), None)   # the key of the story file, also for coder-505.md
            c, u = compare(a, b, key); record(str(rel), c, u)
def fkey(base, r):   # (epic of the feature file, title): the same title can exist in two epics
    m = re.search(r"\.\./epics/(E\d)-", (base / r).read_text()); return (m.group(1) if m else "?", title(base / r))
ptit = {fkey(pub, r): r for r in pf if r.parts[0] == "features" and r.name not in ("E1.md", "E2.md", "E4.md")}
ntit = {fkey(new, r): r for r in nf if r.parts[0] == "features" and r.name not in ("E1.md", "E2.md")}
paired = set(); paired_old = set(); paired_new = set()
for t in sorted(set(ptit) & set(ntit)):                                           # feature files, paired by epic and title
    a = (pub / ptit[t]).read_text().splitlines(); b = (new / ntit[t]).read_text().splitlines(); paired_old.add(ptit[t]); paired_new.add(ntit[t])
    if a != b:
        c, u = compare(a, b)
        if ptit[t] != ntit[t]: c.add("id renumbered with the same owner")
        record(f"{ptit[t]} -> {ntit[t]}", c, u)
for r in ("features/E1.md", "features/E2.md"):
    a = (pub / r).read_text().splitlines(); b = (new / r).read_text().splitlines()
    if a != b: c, u = compare(a, b); record(r, c, u)
wm_rx = re.compile(r"\*\*E\d-F\d+-S\d+\*\* \["); ep_rx = re.compile(r"### \d+\. E\d-F\d+-S\d+ \[")
for name, rx, ol, nl in (("WORK-MAP.md", wm_rx, [pub / "WORK-MAP.md"], [new / "WORK-MAP.md"]),
                         ("epics (E1, E2 and E4 files, by story block)", ep_rx, sorted((pub / "epics").glob("*.md")), sorted((new / "epics").glob("*.md")))):
    ob, opre = blocks(ol, rx); nb, npre = blocks(nl, rx); cls_all = set(); un_all = []
    for k in sorted(set(ob) | set(nb), key=lambda x: (x is None, x)):
        if k in ob and k in nb:
            if ob[k] != nb[k]:
                c, u = compare(ob[k], nb[k], k); cls_all |= c; un_all += u
        elif k in ob and k in FIVE: cls_all.add("moved to Iteration 5")
        elif k in nb: cls_all.add("owner change") if k in MOVED else un_all.append(f"block of key {k} only in the rebuilt folder")
        else: un_all.append(f"block of key {k} only in the published copy")
    for fname in sorted(set(opre) & set(npre)):                                    # the preamble of each epic file, E4 has no counterpart
        c, u = compare(opre[fname], npre[fname]); cls_all |= c; un_all += u
    if set(opre) - set(npre) or any(l.startswith("## E4") for pl in opre.values() for l in pl): cls_all.add("E4 removal")
    record(name, cls_all, un_all)
is_feat = lambda r: r.parts[0] == "features" and r.name not in ("E1.md", "E2.md", "E4.md")
for r in sorted(r for r in pf if r.suffix == ".md" and (r not in nf or (is_feat(r) and r not in paired_old))):   # in the old copy with no counterpart
    if r in nf and not is_feat(r): continue
    name = "E4 removal" if "E4" in r.name else "moved to Iteration 5" if r.parts[0] == "stories" and r.stem.isdigit() and int(r.stem) in FIVE else "UNEXPLAINED"
    res[f"only in the published copy (no counterpart): {r}"] = [name]
for r in sorted(r for r in nf if r.suffix == ".md" and is_feat(r) and r not in paired_new):                         # in the new folder with no counterpart
    res[f"only in the rebuilt folder (no counterpart): {r} ({title(new / r)})"] = ["feature file added"]
for r in sorted(pf & nf):
    if r.suffix == ".json" and (pub / r).read_bytes() != (new / r).read_bytes(): res[str(r)] = ["see the key comparison (t12-stories-keys.log)"]
tot = collections.Counter(c for v in res.values() for c in v)
print("differing or missing items:", len(res)); print("items per class:", dict(tot))
print("UNEXPLAINED lines:", len(unexplained))
for f, l in unexplained[:60]: print("  ", f, "::", l)
for k, v in sorted(res.items()): print(f"{k}: {', '.join(v) or 'normalisation only'}")
