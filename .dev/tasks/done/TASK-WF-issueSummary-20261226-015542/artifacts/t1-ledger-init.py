"""Build the first places ledger from the three hit files (Task 1). Run from the repository root."""
import sys, collections
art = sys.argv[1]
rows = collections.OrderedDict()
for name in ("t1-hits-core.txt", "t1-hits-wide.txt", "t1-hits-scripts.txt"):
    for raw in open(f"{art}/{name}", encoding="utf-8"):
        term, rest = raw.rstrip("\n").split("\t", 1)
        if rest == "no match":
            continue
        path, line, _ = rest.split(":", 2)
        rows.setdefault((path, int(line)), []).append(term)
with open(f"{art}/places-ledger.md", "w", encoding="utf-8") as out:
    out.write("# Places ledger (issue 919)\n\nOne row per candidate place. Disposition is an entry id (P-n) or `ruled out:` with a reason.\n\n")
    out.write("| file | line | found by | disposition |\n|---|---|---|---|\n")
    for (path, line), terms in sorted(rows.items()):
        found = "; ".join(dict.fromkeys(terms))
        out.write(f"| {path} | {line} | {found} | |\n")
print(len(rows))
