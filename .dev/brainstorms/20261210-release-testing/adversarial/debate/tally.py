"""Tally advocate vote tables. Usage: uv run python -I tally.py <round-tag> (reads round<tag>-v{1,2,3}.md, writes votes-<tag>.tsv and contested-<tag>.md)."""
import re, sys, collections

tag = sys.argv[1]
votes = {}  # id -> {advocate: (token, raw, why)}
for n in (1, 2, 3):
    for ln in open(f"round{tag}-v{n}.md"):
        m = re.match(r"\|\s*([SCX]-\d{3})\s*\|\s*(.+?)\s*\|\s*(.*?)\s*\|\s*$", ln)
        if not m:
            continue
        raw = m.group(2).strip().strip("`")
        token = re.match(r"(V1|V2|V3|MERGE|CUT)", raw)
        votes.setdefault(m.group(1), {})[n] = (token.group(1) if token else "?", raw, m.group(3))

def key(i):
    return (i[0], int(i[2:]))
ids = sorted(votes, key=key)
rows, contested = [], []
stat = collections.Counter()
for i in ids:
    toks = [votes[i].get(n, ("?", "", ""))[0] for n in (1, 2, 3)]
    c = collections.Counter(toks).most_common()
    top, cnt = c[0]
    if "?" in toks:
        status = "INCOMPLETE"
    elif cnt == 3:
        status = "UNANIMOUS"
    elif cnt == 2:
        status = "MAJORITY"
    else:
        status = "SPLIT"
    stat[status] += 1
    rows.append((i, *toks, status, top if cnt >= 2 else "-"))
    if status in ("SPLIT", "INCOMPLETE") or (status == "MAJORITY" and top == "MERGE"):
        contested.append(i)
with open(f"votes-{tag}.tsv", "w") as f:
    f.write("point\tV1adv\tV2adv\tV3adv\tstatus\twinner\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
with open(f"contested-{tag}.md", "w") as f:
    f.write(f"# Contested after round {tag}\n\nPoints with no majority (SPLIT), or a majority that only says MERGE without agreeing which parts.\n\n")
    f.write("| Point | V1 adv | V2 adv | V3 adv | Status |\n|---|---|---|---|---|\n")
    for i in contested:
        r = [x for x in rows if x[0] == i][0]
        f.write(f"| {i} | {votes[i][1][1]} | {votes[i][2][1]} | {votes[i][3][1]} | {r[4]} |\n")
print(dict(stat), "total", len(ids), "contested", len(contested))
