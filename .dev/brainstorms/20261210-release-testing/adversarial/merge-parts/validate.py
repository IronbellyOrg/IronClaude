"""Post-merge consistency checks on merged-output.md. Usage (from adversarial/): uv run python -I merge-parts/validate.py
Prints PASS or FAIL per check and exits 0; the caller reads the lines."""
import re, collections

t = open("merged-output.md").read()
lines = t.splitlines()
res = []


def check(name, ok, detail=""):
    res.append((name, ok, detail))


# 1. decision ids: every referenced D<n>.<n> is defined (bold definition at line start or inline "**D<n>.<n>")
defined = set(re.findall(r"\*\*D(\d+\.\d+)\b", t))
refs = collections.Counter(re.findall(r"\bD(\d+\.\d+)\b", t))
missing = sorted(r for r in refs if r not in defined)
check("decision ids referenced are defined", not missing, f"defined {len(defined)}, referenced {len(refs)}, missing {missing}")

# 2. section references
h2 = set(re.findall(r"^## (\d+)\.", t, re.M))
secrefs = set(re.findall(r"\b[Ss]ections? (\d+)\b", t))
bad = sorted(s for s in secrefs if s not in h2)
check("section references resolve", not bad, f"bad {bad}")

# 3. catalogue table
m = re.search(r"^## 4\..*?(?=^## 5\.)", t, re.S | re.M)
sec4 = m.group(0)
rows = []
for ln in sec4.splitlines():
    c = [x.strip() for x in ln.strip().strip("|").split("|")]
    if ln.startswith("|") and re.fullmatch(r"[UQSMAH]\d+", c[0]):
        rows.append(c)
hdr = next(ln for ln in sec4.splitlines() if ln.startswith("| id"))
cols = [x.strip() for x in hdr.strip().strip("|").split("|")]
ib, iw, iwho = cols.index("blocks"), cols.index("when"), cols.index("who")
ids = [r[0] for r in rows]
cnt = collections.Counter(r[ib] for r in rows)
every = [r[0] for r in rows if r[iw].startswith("every")]
check("catalogue has 30 unique rows", len(rows) == 30 and len(set(ids)) == 30, f"rows {len(rows)} unique {len(set(ids))}")
expected = ["U1", "U2", "U3", "U4", "Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "M1", "M2", "A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "H1"]
check("catalogue ids equal the planned 30", sorted(ids) == sorted(expected), f"diff {sorted(set(ids) ^ set(expected))}")
hard = sorted(r[0] for r in rows if r[ib] == "hard")
check("hard set is the 12 planned rows", hard == sorted(["U1", "U2", "U3", "U4", "A1", "A2", "A3", "A4", "A6", "A7", "Q5", "Q6"]), f"hard {hard}")
check("who column is agent or human only", all(r[iwho] in ("agent", "human") for r in rows), str(collections.Counter(r[iwho] for r in rows)))
check("blocks column is hard, yes or no only", set(cnt) <= {"hard", "yes", "no"}, str(dict(cnt)))
print("derived counts: rows", len(rows), "blocks", dict(cnt), "every", len(every), every)

# 4. row ids named anywhere exist
named = set(re.findall(r"\b([UQSMAH]\d)\b", t))
unknown = sorted(n for n in named if n not in set(ids))
check("row ids named in text exist in the table", not unknown, f"unknown {unknown}")

# 5. retired terms must be gone
for term, why in [(r"agent-here", "merged into who=agent"), (r"agent-worker", "merged into who=agent"), (r"\bcomputed\b", "replaced by verdict"),
                  (r"93\.3", "old worked score"), (r"C[1-6] (Install|Data|Security|Regression|Real|Measurement)", "old criteria table"),
                  (r"post_test_paths", "dropped fallback (allowed only in the left-out list)"), (r"lastEditedAt", "cut (allowed only in left-out or UNVERIFIED context)"),
                  (r"install-run\.sh", "fourth script (allowed only in questions and left-out)"), (r"created\.tsv", "cut (left-out only)")]:
    hits = [i + 1 for i, ln in enumerate(lines) if re.search(term, ln) and not ln.lstrip().startswith("<!--")]
    sec = [next((re.match(r"^## (\d+)", lines[j]).group(1) for j in range(i, -1, -1) if lines[j].startswith("## ")), "?") for i in [h - 1 for h in hits]]
    check(f"retired term /{term}/ ({why})", not hits or set(sec) <= {"11", "12"}, f"lines {hits} in sections {sorted(set(sec))}")

# 6. record.sh check tokens and exit codes appear in section 8
s8 = re.search(r"^## 8\..*?(?=^## 9\.)", t, re.S | re.M).group(0)
for tok in ["none", "head_moved", "nogo", "incomplete", "author_untrusted", "row_changed", "scorecard_version", "read_failed"]:
    check(f"section 8 names token {tok}", f"`{tok}`" in s8 or tok in s8)
check("section 8 has RECORD ok line and exit codes 0, 1, 2", "RECORD ok" in s8 and all(x in s8.lower() for x in ("exit 0", "exit 1", "exit 2")))
check("section 8 has --head and pin rule", "--head" in s8 and "match-head-commit" in s8)

# 7. promotion tokens named in the doc appear in the D2.5 table
s2 = re.search(r"^## 2\..*?(?=^## 3\.)", t, re.S | re.M).group(0)
for tok in ["wrong_remote", "no_staging", "merge_commit_off", "not_on_daily", "staging_has_unmerged_fixes", "no_new_tree", "version_mismatch", "version_already_tagged", "no_pr_checks", "checks_failed", "candidate_open"]:
    check(f"section 2 table has token {tok}", f"`{tok}`" in s2)

# 8. numbers the text quotes
for pat, want in [(r"\b17 `?every`? rows", "17"), (r"\b12 `?hard`? rows", "12")]:
    for ln in lines:
        mm = re.search(pat, ln)
        if mm:
            check(f"quoted count '{mm.group(0)}' matches the table", (len(every) == 17) if want == "17" else (len(hard) == 12), f"table: every {len(every)}, hard {len(hard)}")
            break
# 9. size and form
check("no em or en dash", not re.search(r"[—–]", t))
check("no branch names", not re.search(r"\b(integration|master)\b", t))
check("title and provenance header present", t.startswith("# Requirements for the release-testing skill") and "Provenance: This document was produced by /sc:adversarial" in t)
check("provenance tag count >= 40", t.count("Source:") >= 40, str(t.count("Source:")))
check("mentions 429 closing note and rehearsal", "rehearsal" in t and "429" in t)
check("has a Deliberately left out section and open questions", "Deliberately left out" in t and "Open questions" in t)
# checks added for the post-merge fixes F1 to F17
check("fix F1: X comes from the open candidate", "open candidate" in t and "candidate_open" in t)
check("fix F1: 'just-closed' is gone", "just-closed" not in t and "just closed" not in t)
check("fix F4: coder_pin is in the evidence format (section 4)", "coder_pin" in sec4)
check("fix F2: not_applicable is a per-row field", "not_applicable" in s8)
check("fix F3: RERUN is not a stored status", not re.search(r"status[^\n]*\bRERUN\b", s8))
check("fix F5: both checkbox forms are counted", "- [x]" in sec4)
check("fix F15: newest attempt decides for CI", "newest attempt" in t)
check("fix F16: fix PRs are merged only after green Tests on the PR head", "fix PR" in t and "Tests" in t and "pr-submit" in t)
check("fix F17: no-effect list is .dev/** only", ".dev/**" in t and "release-procedure.md` and `docs/developer-guide/branch-protection.md" not in t)
check("question 12 asks about the rehearsal before the first promotion", "rehearsal come before" in t)
q = re.search(r"^## 12\..*", t, re.S | re.M).group(0)
check("section 12 has exactly 12 questions", len(re.findall(r"^\d+\. \*\*", q, re.M)) == 12, str(len(re.findall(r"^\d+\. \*\*", q, re.M))))
# checks added for fix cycle 2 (G1 to G12)
s1 = re.search(r"^## 1\..*?(?=^## 2\.)", t, re.S | re.M).group(0)
tbl = [ln for ln in s1.splitlines() if re.match(r"^\| [1-9] \|", ln)]
check("G8: the D1.2 resume table has 8 rows", len(tbl) == 8, str(len(tbl)))
check("G7: no 'settings templates' and no 'as S2' / 'paths as' indirection in the catalogue", not re.search(r"settings templates|paths as S\d|paths as M\d", sec4))
whens = [r[iw] for r in rows if r[iw].startswith("paths")]
bare = [w for w in whens if re.search(r"(^|[ ,:])(hooks|commands|skills|agents|cli)/", w)]
check("G7: every paths: glob starts at the repo root (no bare hooks/, commands/, cli/)", not bare, str(bare))
check("G6: not_applicable is limited to S9 with coder_template: none", "S9" in s8 and "coder_template: none" in s8 and "row_changed" in s8)
check("G10: STALE covers a PASS or a FAIL", re.search(r"STALE[^\n]{0,80}PASS or (a )?FAIL", t) is not None)
check("G11: four blocking Coder rows", "four blocking Coder rows" in t)
check("G9: post-release does not call check", "does not call `check`" in t)
check("G5: Coder rows are an exception to the kept PASS", "exception" in re.search(r"^## 6\..*?(?=^## 7\.)", t, re.S | re.M).group(0))
check("G2: fix PR body names candidate #<parent>", "candidate #<parent>" in t)
check("G1: newest promotion merge lookup", "newest promotion merge" in t)
print()
for name, ok, d in res:
    print(("PASS " if ok else "FAIL ") + name + (f"  [{d}]" if d and not ok else ""))
print("\nsummary:", sum(1 for r in res if r[1]), "pass,", sum(1 for r in res if not r[1]), "fail")
