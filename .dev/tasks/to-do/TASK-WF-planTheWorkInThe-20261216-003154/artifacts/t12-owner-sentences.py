"""Owner sentences of the handoff folder, markdown side (the stories.json side is t12-owner-sentences-diff.py).
Every sentence with 'Different owners', 'Owners differ', 'Same owner', 'has the same owner', "both are X's" or 'owners are both' is judged against
plan/SPLIT-ALL.tsv for the stories it names (the story of the file or of the block, plus the #numbers in the sentence). A line of WORK-MAP.md is one
story block; a story file is one story. The scan runs twice: on the published copy (snapshot folder, owners of the snapshot) and on the rebuilt
folder (new owners). A sentence judged wrong in the rebuilt folder that is not already judged wrong, word for word, in the old copy is NEW and fails.
The judge is a heuristic: a sentence may name stories that are not in the plan (not judged) or one block may hold several decision rows; the old-copy
comparison is what keeps it honest. Run from the planning folder."""
import json, re, sys
from pathlib import Path
R = Path(".")
DIFF = re.compile(r"(?i)different owners?|owners? differ")
SAME = re.compile(r"(?i)same owner|both are (?:Ryan|Clay|William)'s|owners are both|both belong to")


def owners(p):
    d = {}
    for l in p.read_text().splitlines():
        f = l.split("\t")
        if f[0].isdigit(): d[int(f[0])] = f[2]
    return d


def scan(folder, own):
    stories = json.loads((folder / "stories.json").read_text())
    judged = 0
    wrong = {}
    for p in sorted(folder.rglob("*.md")):
        me = next((s["key"] for s in stories if s["file"] == p.name), None) if "stories" in p.parts else None
        for line in p.read_text().splitlines():
            mk = re.match(r"\*\*E\d-F\d+-S\d+\*\* .*?\(key (\d+)\):", line)
            if p.name == "WORK-MAP.md" and mk: me = int(mk.group(1))   # the big file holds one block per story
            for sent in re.split(r"(?<=[.;)]) (?=[A-Z#])| \| ", line):
                d, s = bool(DIFF.search(sent)), bool(SAME.search(sent))
                if d == s: continue
                keys = [int(x) for x in re.findall(r"#(\d+)", sent) if int(x) in own]
                if me is not None and me in own and me not in keys: keys = [me] + keys
                keys = list(dict.fromkeys(keys))
                if len(keys) < 2: continue
                judged += 1
                ow = {own[k] for k in keys}
                if (d and len(ow) == 1) or (s and len(ow) > 1): wrong[sent.strip()] = (p.name, keys, sorted(ow))
    return judged, wrong


oj, old = scan(R / "snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4", owners(R / "snapshots/before-handoff-rebuild-15dec/plan/SPLIT-ALL.tsv"))
nj, new = scan(R / "plan/work-map/iteration-4", owners(R / "plan/SPLIT-ALL.tsv"))
fresh = {k: v for k, v in new.items() if k not in old}
print(f"sentences judged: old copy {oj}, rebuilt folder {nj}; judged wrong: old copy {len(old)}, rebuilt folder {len(new)}; new in the rebuilt folder: {len(fresh)}")
for k, (f, keys, ow) in sorted(fresh.items()): print(f"NEW {f} keys {keys} owners {ow}: ...{k[:300]}")
sys.exit(1 if fresh else 0)
