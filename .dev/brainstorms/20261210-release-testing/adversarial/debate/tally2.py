"""Final votes after round 2. Usage: uv run python -I tally2.py
Reads round1-v{1,2,3}.md (votes and A-lines) and round2-v{1,2,3}.md (revised votes: Point | R1 | R2 | Why).
A later vote replaces an earlier one. Writes votes-final.tsv, assumptions-final.tsv and convergence.md."""
import re, collections

TOK = re.compile(r"(V1|V2|V3|MERGE|CUT)")
final, changed = {}, collections.Counter()
for n in (1, 2, 3):
    for ln in open(f"round1-v{n}.md"):
        m = re.match(r"\|\s*([SCX]-\d{3})\s*\|\s*(.+?)\s*\|", ln)
        if m:
            final.setdefault(m.group(1), {})[n] = m.group(2).strip().strip("`")
for n in (1, 2, 3):
    for ln in open(f"round2-v{n}.md"):
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) >= 4 and re.fullmatch(r"[SCX]-\d{3}", cells[0]):
            new = cells[2].strip("`")
            if TOK.match(new):
                if final[cells[0]][n] != new:
                    changed[n] += 1
                final[cells[0]][n] = new


def key(i):
    return (i[0], int(i[2:]))


rows, stat = [], collections.Counter()
for i in sorted(final, key=key):
    toks = [(TOK.match(final[i][n]).group(1) if TOK.match(final[i][n]) else "?") for n in (1, 2, 3)]
    top, cnt = collections.Counter(toks).most_common(1)[0]
    status = "UNANIMOUS" if cnt == 3 else "MAJORITY" if cnt == 2 else "SPLIT"
    stat[status] += 1
    rows.append((i, *toks, status, top if cnt >= 2 else "-"))
with open("votes-final.tsv", "w") as f:
    f.write("point\tV1adv\tV2adv\tV3adv\tstatus\twinner\n")
    for r in rows:
        f.write("\t".join(r) + "\n")

with open("votes-final-raw.md", "w") as f:
    f.write("# Final votes with the advocates' own words (after round 2)\n\n| Point | Status | V1 advocate | V2 advocate | V3 advocate |\n|---|---|---|---|---|\n")
    for r in rows:
        f.write(f"| {r[0]} | {r[4]} {r[5]} | {final[r[0]][1]} | {final[r[0]][2]} | {final[r[0]][3]} |\n")

a = {}
for n in (1, 2, 3):
    for ln in open(f"round1-v{n}.md"):
        m = re.search(r"(A-0\d\d)\*{0,2}\s*[:\-]?\s*\**\s*(ACCEPT|REJECT|QUALIFY)", ln)
        if m:
            a.setdefault(m.group(1), {})[n] = m.group(2)
astat, asplit = collections.Counter(), []
with open("assumptions-final.tsv", "w") as f:
    f.write("id\tV1adv\tV2adv\tV3adv\tstatus\twinner\n")
    for i in sorted(a):
        t = [a[i].get(n, "?") for n in (1, 2, 3)]
        top, cnt = collections.Counter(t).most_common(1)[0]
        st = "UNANIMOUS" if cnt == 3 else "MAJORITY" if cnt == 2 else "SPLIT"
        astat[st] += 1
        if st == "SPLIT":
            asplit.append(i)
        f.write(f"{i}\t" + "\t".join(t) + f"\t{st}\t{top if cnt >= 2 else '-'}\n")

agreed = stat["UNANIMOUS"] + stat["MAJORITY"] + astat["UNANIMOUS"] + astat["MAJORITY"]
total = len(rows) + len(a)
merge_agreed = sum(1 for r in rows if r[4] != "SPLIT" and r[5] == "MERGE")
split = [r[0] for r in rows if r[4] == "SPLIT"] + asplit
with open("convergence.md", "w") as f:
    f.write(f"points S,C,X: {len(rows)} ({dict(stat)}); points A: {len(a)} ({dict(astat)})\n")
    f.write(f"agreed (unanimous or majority on the same token) = {agreed} of {total} = {agreed / total:.3f}\n")
    f.write(f"of the agreed S,C,X points, those whose agreed token is MERGE (parts still to settle) = {merge_agreed}\n")
    f.write(f"split points: {', '.join(split)}\n")
    f.write(f"votes changed in round 2 per advocate: {dict(changed)}\n")
print(open("convergence.md").read())
