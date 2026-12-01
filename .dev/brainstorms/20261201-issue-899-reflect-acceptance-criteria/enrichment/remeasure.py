"""Re-measure the two evidence sets of issue 899 (read-only).

Usage (from the repo root):
    gh issue list --repo IronbellyOrg/IronClaude --state open --limit 500 \
        --json number,title,body,labels > /tmp/open_issues.json
    uv run python -I <this file> /tmp/open_issues.json /home/coder/workspaces

Part 1: classify open issues by how their acceptance criteria are written.
Part 2: count reflect pre runs (tier_decision.yaml) and split issue-derived ones.

Definitions (the issue did not record its own, so these are ours):
  AC-heading   : a heading named "Acceptance Criteria" whose section has a checkbox item
  Done-when    : a heading starting "Done when" (no AC-heading present)
  free-form    : neither
  pre run      : tier_decision.yaml under a folder named reflect/pre or reflect-pre
  distinct     : de-duplicated by SHA-1 of the file content (copies across worktrees
                 and fixtures collapse to one)
  issue-derived: the run's source.md (found up to 6 folders above) starts "# Summary: #<N> "
"""
import collections
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

import yaml


def sections(body, name_re):
    out, lines, i = [], body.splitlines(), 0
    while i < len(lines):
        m = re.match(r"^(#{1,6})\s*(.+?)\s*$", lines[i])
        if m and re.fullmatch(name_re, re.sub(r"[\*`]", "", m.group(2)).strip().lower()):
            lvl, j, blk = len(m.group(1)), i + 1, []
            while j < len(lines):
                m2 = re.match(r"^(#{1,6})\s", lines[j])
                if m2 and len(m2.group(1)) <= lvl:
                    break
                blk.append(lines[j])
                j += 1
            out.append(blk)
            i = j
        else:
            i += 1
    return out


def kind(blks):
    txt = "\n".join("\n".join(b) for b in blks)
    if re.search(r"^\s*[-*]\s*\[[ xX]\]\s+\S", txt, re.M):
        return "checkbox"
    if re.search(r"^\s*(?:[-*]|\d+[.)])\s+(?!\[[ xX]\])\S", txt, re.M):
        return "bullets"
    return "prose" if txt.strip() else "empty"


def part1(path):
    issues = json.load(open(path))
    shape, kinds, by_type = collections.Counter(), collections.Counter(), collections.Counter()
    both = 0
    for i in issues:
        body = i["body"] or ""
        labels = [l["name"].lower() for l in i["labels"]]
        t = "bug" if ("bug" in labels or i["title"].lower().startswith("[bug")) else "other"
        ac = sections(body, r"acceptance criteria|acceptance.*")
        dw = sections(body, r"done when.*")
        both += bool(ac and dw)
        if ac and kind(ac) == "checkbox":
            s = "AC-heading"
            kinds[("AC", "checkbox")] += 1
        elif dw:
            s = "Done-when"
            kinds[("DW", kind(dw))] += 1
        elif ac:
            s = "AC-heading(no checkbox)"
        elif sections(body, r"expected behaviou?r.*"):
            s = "Expected-behavior"
        else:
            s = "free-form"
        shape[s] += 1
        by_type[(t, s)] += 1
    print("PART 1: open issues", len(issues))
    print(" shapes", dict(shape))
    print(" Done-when / AC content kinds", dict(kinds))
    print(" issues with both headings", both)
    print(" by type", dict(by_type))


def part2(root):
    found = subprocess.run(
        ["find", root, "-name", "tier_decision.yaml", "-not", "-path", "*/.git/*", "-not", "-path", "*/node_modules/*"],
        capture_output=True, text=True, timeout=300,
    ).stdout.split()
    pre = [
        f
        for f in found
        if re.search(r"/(reflect/pre|reflect-pre|reflect/pre-[^/]+)/artifacts/tier_decision\.yaml$", f)
    ]
    seen = {}
    for f in pre:
        raw = open(f, "rb").read()
        h = hashlib.sha1(raw).hexdigest()
        if h in seen:
            continue
        try:
            d = yaml.safe_load(raw)
        except Exception:
            continue
        if isinstance(d, dict):
            seen[h] = (f, d)

    def head_of_source(f):
        # Runs written under <repo>/.dev/reflect/pre-<task>-<ts>/ list their spec in
        # artifacts/input-snapshot.yaml (JSON); resolve source.md from there first.
        snap = os.path.join(os.path.dirname(f), "input-snapshot.yaml")
        if os.path.exists(snap):
            try:
                files = json.load(open(snap)).get("file_list", [])
                repo = f.split("/.dev/")[0]
                for entry in files:
                    if entry["path"].endswith("/source.md") or entry["path"] == "source.md":
                        s = os.path.join(repo, entry["path"])
                        if not os.path.exists(s):
                            # the package moved (to-do -> done/archive): find it by name
                            pkg = os.path.basename(os.path.dirname(entry["path"]))
                            hits = glob.glob(os.path.join(repo, ".dev", "tasks", "*", pkg, "source.md"))
                            s = hits[0] if hits else s
                        if os.path.exists(s):
                            return open(s, errors="ignore").read(600)
            except Exception:
                pass
        p = os.path.dirname(f)
        for _ in range(6):
            p = os.path.dirname(p)
            s = os.path.join(p, "source.md")
            if os.path.exists(s):
                return open(s, errors="ignore").read(600)
        return None

    c = collections.Counter()
    for f, d in seen.values():
        s = head_of_source(f)
        k = "issue-derived" if s and re.search(r"^# Summary: #\d+ ", s, re.M) else ("workflow-other" if s else "no-source")
        c[(k, "total")] += 1
        c[(k, "parsed-sparse")] += d.get("coverage_degraded") == "parsed-sparse"
        c[(k, "tier2")] += d.get("selected_tier") == 2
    print("PART 2: tier_decision.yaml files", len(found), "| in a pre layout", len(pre), "| distinct by content", len(seen))
    for k in sorted(c):
        print(" ", k, c[k])
    rules = collections.Counter(
        str(d.get("fired_rule_number")) for _, d in seen.values() if d.get("selected_tier") == 2
    )
    print("  Tier 2 runs by recorded fired_rule_number (as written by the run, not recomputed):", dict(rules))
    print(
        "  ALL: sparse",
        sum(d.get("coverage_degraded") == "parsed-sparse" for _, d in seen.values()),
        "tier2",
        sum(d.get("selected_tier") == 2 for _, d in seen.values()),
    )


if __name__ == "__main__":
    part1(sys.argv[1])
    part2(sys.argv[2])
