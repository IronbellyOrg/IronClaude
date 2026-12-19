"""Join description sizes with unique Skill-tool call counts (counts only). Run: uv run python -I table.py"""
import json, re, collections, pathlib
here = pathlib.Path(__file__).parent
rows = json.load(open(here / "sizes.json"))
calls = collections.Counter()
for l in open(here / "skillcalls-unique-ids.txt"):
    m = re.search(r'"skill":"([^"]+)"', l)
    if m:
        calls[m.group(1)] += 1

entries = {}
for x in rows:
    key = ("cmd" if x["kind"] == "command" else "skill", x["dir"])
    if key in entries and x["source"] == "main-checkout-skills":
        continue
    entries[key] = x

out = []
cmds = {k[1] for k in entries if k[0] == "cmd"}
for (kind, d), x in entries.items():
    if kind == "cmd":
        label = "sc:" + d
        n = calls[label]
        pair = ("sc-" + d + "-protocol") in {k[1] for k in entries if k[0] == "skill"}
        grp = "command"
    else:
        label = d
        alias = x["name"] or d
        n = calls[d] + (calls[alias] if alias != d else 0)
        base = d[3:-9] if d.startswith("sc-") and d.endswith("-protocol") else None
        pair = bool(base and base in cmds)
        grp = "bmad" if d.startswith("bmad-") else ("protocol" if d.startswith("sc-") else "other")
        if grp == "protocol" and not pair:
            pair = False
    out.append((label, grp, x["desc_chars"], round(x["desc_chars"] / 2.72), "twice(pair)" if pair else "once", n))

out.sort(key=lambda r: -r[2])
tot = collections.defaultdict(lambda: [0, 0, 0])
for r in out:
    t = tot[r[1]]
    t[0] += 1; t[1] += r[2]; t[2] += r[5]
with open(here.parent / "size-table.md", "w") as f:
    f.write("# Per-entry size table (description characters only; tokens at 2.72 chars per token)\n\n")
    f.write("Calls = unique Skill-tool call ids over all transcripts (name and alias summed; counts only).\n\n")
    f.write("| group | entries | description chars | est tokens | unique Skill calls |\n|---|---|---|---|---|\n")
    for g, (n, c, k) in sorted(tot.items()):
        f.write(f"| {g} | {n} | {c} | {round(c/2.72)} | {k} |\n")
    f.write("\n## 40 largest entries\n\n| entry | group | desc chars | est tokens | listed | unique Skill calls |\n|---|---|---|---|---|---|\n")
    for r in out[:40]:
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} |\n")
    # concentration of calls
    allc = sum(r[5] for r in out)
    f.write(f"\nCalls to our entries: {allc} of {sum(calls.values())} total unique Skill calls.\n")
    byc = sorted(out, key=lambda r: -r[5])
    run = 0
    for i, r in enumerate(byc, 1):
        run += r[5]
        if run >= 0.9 * allc:
            f.write(f"90 percent of calls to our entries go to the top {i} entries (of {len(out)}); {sum(1 for r in out if r[5]==0)} entries were never called.\n")
            break
    zero = [r for r in out if r[5] == 0]
    f.write(f"Never-called entries: {len(zero)}, together {sum(r[2] for r in zero)} description chars.\n")
print(open(here.parent / "size-table.md").read())
