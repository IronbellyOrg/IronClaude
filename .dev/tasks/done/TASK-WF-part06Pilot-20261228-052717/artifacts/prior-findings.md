# Coordinator plan review: part 06 pilot cases

review: coordinator decision 20261228T052644Z-1671-p06-plan (message msg_e19abeda617c). The coordinator returned plan eb19abc3565b, "not approved yet". Each item below is required before approval. F is `.dev/eval-workspaces/exp-find-then-disprove/`.

## Blocking

- **C1** Blocking (Safety): the second reader must be limited to saved text. Task 2 or 3 copies the packet to a folder outside the repository; the reader is told to read only that copy (the coordinator starts it there); nothing in the packet points back to the checkout.
- **C2** Blocking (Decision): drop the planter's wrong-result sentence from the packet. FR-08 allows only the planted place; FR-34 reveals that sentence at labelling. The sentence is still kept for the case record.
- **C3** Blocking (Missing): candidates are rejected one at a time in slot order, and a test checks that the draw file and the case list equal a fresh draw from the seed, the candidate list and the rejections file.
- **C4** Blocking (Safety): the new test scans every file under `F/review/`, the reader's free text included, for secrets (`casecheck.secret_lines`). The repository is public.
- **C5** Blocking (Decision): export the change with `candidates.diff_text` (`F/ftd/candidates.py:76-79`), not plain `git diff`.
- **C6** Blocking (Decision): the test compares the pilot and spare ids without order, because the seed decides which id is the spare.
- **C7** Blocking (Missing): correct the `F/README.md` line that says no seed is written in the folder; the draw file and case list header hold the seed.
- **C8** Blocking (Missing): planted shell scripts also get a syntax check, `bash -n` only; they are never run.

## Findings block

```findings-v1
{"id": "C1", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "Send the coordinator the packet's path and wait.", "refs": ["FR-08"], "claim": "A reader started in the checkout can see which cases are planted."}
{"id": "C2", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "for a planted case, the planted place and wrong result", "refs": ["FR-08", "FR-34"], "claim": "The reader sees the wrong-result sentence before labelling."}
{"id": "C3", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "slot holders only, then draw again", "refs": ["FR-32"], "claim": "Nothing shows that the cases are what the seed draws."}
{"id": "C4", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "Save the lines unchanged as `F/review/rulings.jsonl`", "refs": ["NFR-04"], "claim": "A secret in reader text could be published."}
{"id": "C5", "severity": "MAJOR", "blocking": true, "category": "other", "anchor": "from `git diff --no-color --no-ext-diff", "refs": ["FR-03"], "claim": "The saved change can differ from what the candidate rules read."}
{"id": "C6", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "(ids `p1` to `p3`, uses `pilot`, `pilot`, `spare-pilot`)", "refs": ["FR-32"], "claim": "A fixed order fails when the seed makes another id the spare."}
{"id": "C7", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "add the new files to `F/README.md`", "refs": ["FR-32"], "claim": "The README stays false about the seed."}
{"id": "C8", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "its added Python lines still parse as part of the new file", "refs": ["FR-05"], "claim": "A planted shell script with a syntax error would pass."}
```
