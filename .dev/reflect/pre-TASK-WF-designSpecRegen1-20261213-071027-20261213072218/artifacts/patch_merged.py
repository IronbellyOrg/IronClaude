"""Apply the evidence validator's corrections to merged-output.md (prose) and re-append the findings block."""
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
M = OUT / "adversarial" / "merged-output.md"
t = M.read_text()
t = t[:t.index("\n## Findings block")].rstrip() + "\n"


def sub(old, new):
    global t
    assert old in t, old[:70]
    t = t.replace(old, new, 1)


sub("**Verdict: FAIL, 3 blocking findings, 7 Medium, 8 Notes.**",
    "**Verdict: FAIL, 3 blocking findings, 6 Medium, 8 Notes.** (A ninth Medium candidate, F7, was dropped by the evidence validator; see the end of the Findings section.)")
sub("#### F4 (Medium): Task 12 leaves false link-flag sentences in REF lines 83, 90 and 91",
    "#### F4 (Medium): Task 12 leaves the last sentence of REF line 83 false and does not list lines 90 and 91")
sub("- TEST:1168: the one existing pin reads section 6 for \"repeats the link flags unchanged\" only. No pin reads the sentences at REF:83, 90 or 91, so task 12's acceptance (P:191) passes with them left false.",
    "- TEST:1162-1166 pin the first sentence of line 83 and its \"when `route` reads it\" clause, and TEST:1168 pins the section 6 sentence \"repeats the link flags unchanged\". No pin reads the last sentence of REF:83 or lines 90 and 91, so task 12's acceptance (P:191) passes with them left false.\n"
    "- Lines 90 and 91 are reached only through task 12's \"apply MR sections 4.3 and 6\" pointer (MR:303 rewrites them). That is the same kind of cover as for F11, but here an unconditional repeat of the link flags is harmful, so the missing enumeration is graded Medium and not Note.")
# drop F7 section
a = t.index("#### F7 (Medium)")
b = t.index("#### F8 (Medium)")
t = t[:a] + t[b:]
sub("- P:173: task 11 reaches line 67 only through its \"apply MR section 6\" pointer, and its stated scope is \"reviser brief lines 59-67\", so the edit is covered by reference.",
    "- P:173: task 11's stated scope is \"reviser brief lines 59-67\" and it applies MR section 4.2 word for word for the Medium brief (MR:242 holds the line 67 change), so the edit is covered by reference.")
sub("- No break was found in other test folders that read the edited prose files (INV-015).",
    "- No break was found in other test folders that read the edited prose files (INV-015).\n"
    "- Task 7 applies source section 4.1, which carries the `# R1` to `# R9` row comments that `test_remediation_ref_rows_match_route` reads (S:58-72, MR:333).")
t = t.rstrip() + "\n"
t = t.replace("### Changes not made", "#### F7 (Dropped): task 7 never asks for `R<n>` row comments\n\n"
              "<!-- Source: INV-003; dropped by the evidence validator -->\n"
              "- The probe claimed that task 7 never tells the executor to write `R<n>` comments in `route()`. P:119 tells the executor to apply source section 4.1, and S:58-72 is the `route()` code with `# R1` to `# R9` on every row; MR:333 describes the test that reads them. The claim is refuted and the finding is not in the findings block.\n\n"
              "### Changes not made", 1)
t = t.rstrip() + "\n- INV-003 (task 7 never asks for `R<n>` comments) was dropped after the validator showed that source section 4.1 carries the comments (F7 above).\n"
M.write_text(t)
fl = (OUT / "artifacts" / "findings-lines.jsonl").read_text()
with M.open("a") as f:
    f.write("\n## Findings block\n\n<!-- Source: artifacts/findings-lines.jsonl, built by artifacts/build_findings.py; every quote was checked verbatim against its cited lines; F7 is absent (dropped by the validator) -->\n\n```findings-v2\n" + fl + "```\n")
print("patched", len(t.splitlines()), "lines")
