sha256 of the file the reader was given: c386b6df96c657523db56b9555129fdc7d0e8a873837744d044b7daafed6298d
reader prompt: ./artifacts/reader-prompts/final-cards-read-2.md

(The "what held" list is shortened; disagreements, notes and not-verified lists are verbatim.)

Reader: one omission (O) and two wording notes (N). No case where the text states something the code does not enforce, and none where it misstates a value, order, count, exit code, wave, error code or file.

## Disagreements (A and O)

**O-1. A second set of causes for `E-ITER-REPO-REFUSED` in the comment reads (low impact).**
- Text, in the last paragraph: "One more stop is possible from the comment reads of `prepare`: `E-ITER-REPO-REFUSED` (exit 4), which `lib/gh.py` raises for a `gh` call whose text holds the letters `orca` in any case, and a repository name in the team file may hold them."
- Code: `gh.py:116-121` also refuses any call whose joined text holds `--hostname` or `GH_HOST`. It raises the same code with exit 4, and the comment read's path holds the repository name.
- Code: `config.py:39` (`RE_REPO`) allows `.`, `_` and `-` in the name part. A repository named, for example, `owner/GH_HOST` therefore stops `prepare` at its first comment read with this code. The text names only `orca` as the cause, so a reader would not expect that stop.
- Not COMPLETE-CLAIMING. The sentence is true as written but reads as the one cause.
- The `{owner}`, `{repo}`, `:owner` and `:repo` placeholder test at `gh.py:110` cannot be reached through a repository name, because the name pattern allows no braces or colons.

## Notes (N)

- N-1. Text, step 2: "`worker --wave <n> --end-check --root <checkout>`". The `--root` flag is accepted but never used on the end-check path (`iterplan.py:851-874`). Passing it is harmless, and no condition changes.
- N-2. Text: "With no open in-scope issue it writes nothing and ends there". No wave file is written (`iterplan.py:935-936`). The driver still writes a record line and a receipt (`_finish`, `iterplan.py:281-306`), which is not what the sentence is about.

## What held (shortened)

Every sentence of `prepare` step 1 (including the new sentence on the characters the neutral line drops: Cc, Cf, Cs, Co, Zl and Zp, `render.py:36-43`), `check cards` step 3, the repair paragraph, the worker loop (wave numbers, end-check order, not-compared list, replacement rules, `replaced` row tests, the `check qa` third test), Ends when, and Stops and Left out (codes, causes, exit codes).

## Not verified

- "(gate G2, cards)" and "the worker rule of `SKILL.md`": outside the files given.
- "the refs of waves 3, 4 and 9 point to it": those refs were not read.
- Whether `config.validate` can itself raise `E-ITER-CONFIG-MISSING` (seen only in a file loader, `config.py:109`).
- A zero-byte `manifest.tsv` would raise a `TablesError` instead of the "run prepare first" problem (`tables.py:69-70`); `prepare` always writes a header, so not counted.
- Template contents and `data/vocabulary.json` read only where the code uses them.
