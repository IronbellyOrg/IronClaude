"""List the saved file snapshots (tree ids) of every usable past code case.

Usage: snapshot-list.py <case-census.json> <out.tsv>
Read-only on the repository: it only reads the census file and writes the list.
"""
import json
import sys

rows = json.load(open(sys.argv[1]))
rows = rows["rows"] if isinstance(rows, dict) else rows
keep = [r for r in rows if r["code"] and r["start_t"] == "tree" and r["cp_t"] == "tree" and r["review2"] and r["ac_block"] and r["complete"]]
keep.sort(key=lambda r: (r["pkg"], r["task"]))
with open(sys.argv[2], "w") as out:
    out.write("package\ttask\tstart_tree\tfailed_tree\taccepted_tree\n")
    for r in keep:
        acc = r["accepted"] if r["acc_t"] == "tree" else "none"
        out.write(f"{r['pkg']}\t{r['task']}\t{r['start']}\t{r['checkpoint']}\t{acc}\n")
print(len(keep), "cases,", sum(1 for r in keep if r["acc_t"] == "tree"), "with an accepted tree,", len({r['pkg'] for r in keep}), "packages")

