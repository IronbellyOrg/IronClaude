"""Reviewer scratch: apply design E1-E19 to a COPY under review/scratch (never the real tree)."""
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])  # scratch root holding src/superclaude/...
SK = ROOT / "src/superclaude/skills/sc-post-release-protocol"
CMD = ROOT / "src/superclaude/commands/post-release.md"
ERR = []


def load(p):
    return p.read_text(encoding="utf-8").split("\n")


def sub(lines, n, old, new):
    i = n - 1
    if lines[i].count(old) != 1:
        ERR.append(f"{n}: before-text not found exactly once: {old[:70]!r}")
        return
    lines[i] = lines[i].replace(old, new)


def whole(lines, n, prefix, new):
    i = n - 1
    if not lines[i].startswith(prefix):
        ERR.append(f"{n}: line does not start with {prefix[:60]!r}")
        return
    lines[i] = new


def delete(lines, a, b, first_prefix=None):
    for k in range(a - 1, b):
        lines[k] = None
    if first_prefix and not (lines_orig[a - 1] or "").startswith(first_prefix):
        ERR.append(f"{a}: delete range start mismatch")


def save(p, lines):
    p.write_text("\n".join(x for x in lines if x is not None), encoding="utf-8")


# ---------------- SKILL
L = load(SK / "SKILL.md")
lines_orig = list(L)
sub(L, 3, "(validated by real end-to-end runs), and human-run e2e test guides", "(validated by real end-to-end runs)")
sub(L, 3, "fully documented, installable by a brand-new user, and hand-testable", "fully documented and installable by a brand-new user")
sub(L, 41, "The release gate tags the version.", "The release step tags the version and merges the release back into the default branch.")
sub(L, 43, "five workstreams", "three workstreams")
delete(L, 48, 49, "- **D")
whole(L, 71, "- **Required:**", "- **Required:** `<version>` (e.g. `v1.4.1`). Resolve its tag by exact name only, with the leading `v` if the tag has one: `git check-ref-format refs/tags/<version>` must pass, then a hit of `git tag --list -- <version>` or of the read-only `git ls-remote --tags origin refs/tags/<version>` counts. A partial or substring name never counts: if only longer names start with it, list them and STOP, never pick one. Do not fetch in this wave.")
whole(L, 73, "- **STOP** if `<version>` resolves", "- **STOP** if `<version>` resolves to no tag locally or on origin: say \"No tag `<version>` found locally or on origin (tags are matched by exact name, with the leading `v`). The release step creates the tag and merges it back; run this after it.\" If origin answered and lacks a tag that exists locally, STOP with \"tag exists only locally\"; if origin could not be reached and the tag is not local, STOP with \"tag not found locally and origin could not be reached\".")
whole(L, 76, "- **Detect previous release tag**", "- **Detect previous release tag** (for additive mode): among prior manifests that name a `tag` (searched as in Wave 1), take the highest tag strictly below `<version>`, compared as version numbers (never as text, never by file time, never by a manifest's `version` field). Read that manifest as the baseline state and record its tag as `<prev_tag>`; the diff uses `<prev_tag>..<this_tag>`. If none exists, there is no baseline and the run is ground-up.")
# E4 insert after 91
L[90] = L[90] + "\n\n**The tag must be local after the fetch.** If `<version>` is not in `git tag --list` after the fetch above, STOP."
sub(L, 95, "Search these locations, newest first:", "Search these locations; rank manifests by their tag, highest first, and skip any manifest that names no tag when choosing the baseline:")
sub(L, 98, "no prior manifest found", "no prior manifest names a tag below `<version>`")
sub(L, 98, "all five workstreams", "all three workstreams")
sub(L, 99, "a prior manifest exists. Compute the delta between the previous release tag and this one", "a prior manifest names a tag below `<version>`. Compute the delta between that baseline tag and this one")
sub(L, 136, "A/B/C/D/E", "A/B/C")
sub(L, 157, "while D is", "while C is")
sub(L, 159, "five-workstream", "three-workstream")
sub(L, 169, "five-workstream", "three-workstream")
sub(L, 169, "(A–E)", "(A-C)")
sub(L, 179, "The five workstreams", "The three workstreams")
delete(L, 189, 192, "**D")
sub(L, 197, ", user-facing test guides (D), sysop-facing test guides (E)", "")
sub(L, 220, ", **user-facing test guides (D)**, **sysop-facing test guides (E)**", "")
whole(L, 223, "- **Test guides**", "- **The report and manifest** land in a discoverable location, default `docs/testing/<version>/` (fall back to `.dev/releases/current/<version>/` if the repo keeps release artifacts under `.dev/`) so the pair travels together.")
sub(L, 272, ',"D":{...},"E":{...}', "")
sub(L, 294, "per-workstream A–E", "per-workstream A-C")
whole(L, 303, "| `<version>` not tagged", "| `<version>` not tagged | STOP (no tag locally or on origin); run it after the release step | none |")
sub(L, 305, "(no deploy assets, no sysop surface)", "(no deploy assets)")
sub(L, 321, "A/B/C/D/E", "A/B/C")
sub(L, 322, "A→E", "A to C")
sub(L, 332, "(A–E)", "(A to C)")
save(SK / "SKILL.md", L)

# ---------------- AD
L = load(SK / "refs/additive-diff.md")
lines_orig = list(L)
sub(L, 14, "plus the `<version>` section of `CHANGELOG.md`.", "plus every `CHANGELOG.md` section above the baseline up to `<version>`, read from the file at the tag (`git show <tag>:CHANGELOG.md`; the headings may omit the leading `v`).")
sub(L, 24, "D (test guide), ", "")
sub(L, 25, "A (update), D (update guide)", "A (update)")
sub(L, 26, "A/D", "A")
sub(L, 27, "B and/or E", "B")
sub(L, 54, "all five workstreams", "all three workstreams")
assert L[50].startswith("- Mark removed capabilities")
L[50] = L[50] + "\n- A manifest written before the guide workstreams were removed may carry `D_user_e2e_guides`, `E_sysop_e2e_guides` and the guide fields of its coverage checklist (any field whose name contains `guide`). Drop them when carrying entries forward; leave earlier guide folders in place as history."
save(SK / "refs/additive-diff.md", L)

# ---------------- PB
L = load(SK / "refs/workstream-playbook.md")
lines_orig = list(L)
sub(L, 3, "five", "three")
delete(L, 12, 13, "- [Workstream D")
sub(L, 40, "(D)", "(A)")
delete(L, 111, 134, "")
save(SK / "refs/workstream-playbook.md", L)

# ---------------- GRE
L = load(SK / "refs/golden-rule-evidence.md")
lines_orig = list(L)
sub(L, 15, "In workstreams D and E", "In workstreams A, B and C")
sub(L, 18, "Workstream E finding no sysop surface, or a repo having no-install-surface, are correct outcomes stated plainly", "A repo having no-install-surface is a correct outcome stated plainly")
delete(L, 24, 24, "- Good: \"No sysop")
save(SK / "refs/golden-rule-evidence.md", L)

# ---------------- manifest
L = load(SK / "templates/post-release-manifest.json")
lines_orig = list(L)
sub(L, 27, '"install": "n/a",', '"install": "n/a"')
delete(L, 28, 29, '      "user_guide"')
sub(L, 58, "},", "}")
delete(L, 59, 70, '    "D_user')
save(SK / "templates/post-release-manifest.json", L)

# ---------------- report
L = load(SK / "templates/post-release-report.md")
lines_orig = list(L)
whole(L, 10, "- **Previous release:**", "- **Baseline (last post-released tag):** `<prev_tag>` (or `none, ground-up run`)")
sub(L, 18, "; no sysop surface", "")
for n in (22, 23, 24):
    cells = L[n - 1].split("|")
    # cells: ['', c1..c6, '']
    if len(cells) != 8:
        ERR.append(f"{n}: report table row has {len(cells)-2} cells")
    else:
        L[n - 1] = "|".join(cells[:5] + [""])
delete(L, 64, 76, "## Workstream D")
sub(L, 83, "`<A–E>`", "`<A-C>`")
delete(L, 89, 89, "- Test guides")
save(SK / "templates/post-release-report.md", L)

# ---------------- deletions of templates
(SK / "templates/user-test-guide.md").unlink()
(SK / "templates/sysop-test-guide.md").unlink()

# ---------------- command
L = load(CMD)
lines_orig = list(L)
sub(L, 3, "user docs, technical docs, install/deploy scripts (validated by real end-to-end runs), and human-run e2e test guides. Runs AFTER the release gate tags a version.", "user docs, technical docs and install/deploy scripts (validated by real end-to-end runs). Runs AFTER the release step tags a version.")
sub(L, 15, "release gate", "release step")
sub(L, 36, "report, manifest, and test guides", "report and manifest")
sub(L, 40, "five workstreams", "three workstreams")
sub(L, 42, ", **D — User-facing e2e human-test guides**, **E — Sysop-facing e2e human-test guides**", "")
sub(L, 77, "five-workstream", "three-workstream")
save(CMD, L)

print("ERRORS:" if ERR else "ALL BEFORE-TEXTS FOUND")
for e in ERR:
    print(" ", e)
