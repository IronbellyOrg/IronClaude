# Files of this folder that are kept out of the repository history

## In plain words

Background: this folder holds the specification of the "remove first" experiment (issue 1670). It is committed so that the eight sub-issues can link to it. Two of its files are generated records of more than 1,000 lines; the owner's rule of 2026-12-23 keeps such records out of the history and lists them with their hash instead. They stay on disk in the worktree that made them.
What each answer does: No answer needed.
Risks: a reader of the committed folder cannot open the two files. Each can be made again with the script named below; a fresh run may differ from the hash here, because the ledgers and review records it reads keep growing.

## The files left out

Measured on 2026-12-25 over all 29 files of the folder (the full count is in the build package, file `artifacts/t6-lines.log`). Every other file has 617 lines or fewer and is committed.

| File (path inside this folder) | Lines | sha256 |
|---|---|---|
| `enrichment/case-census.json` | 3,022 | `a12b90469b84e9c2de431e85eeb0a776f978f06bcffeef2db583e7220b6b682f` |
| `adversarial/adversarial/scoring-record.json` | 1,197 | `bd7f329a0c96462ba7604fa936c697ebd890b9701698922e68b887a243320e03` |

- `enrichment/case-census.json` is left out because it is a generated count of every past task that reached a third attempt; it is made again by `enrichment/case-census.py`, run from the repository root with the output path as its one argument.
- `adversarial/adversarial/scoring-record.json` is left out because it is the generated scoring record of the review debate that chose the base draft of the specification; it is made again by `adversarial/adversarial/build_scoring_record.py`.
