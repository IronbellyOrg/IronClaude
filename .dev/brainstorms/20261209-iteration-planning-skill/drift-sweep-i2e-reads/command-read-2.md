sha256 of the file the reader was given: f89d34247c5053ac3bf3e0b6da7786db4e3d1a9be6a5a9bb072c9cfae526b177
reader prompt: ./artifacts/reader-prompts/command-read-2.md

I sent the full report to team-lead. I found nothing in `iteration-plan.md` that the code contradicts (0 A). I found two omissions (O) and four wording notes (N).

| Status | Result |
|---|---|
| DONE | I read the command text against the driver and the libraries and checked each sentence against the code. |
| NEXT | None from me. The lead decides what to do with the O items. |

- **O-1 (complete-claiming):** The Will Not list of conditions for setting `Approved` matches the guard in `scripts/lib/gh.py:661-755` item for item. But `scripts/lib/apply.py:407-415` and `:478-508` add more reasons it stays unset: the issue is closed, a repeat run already verified the row, a required row is not good, or the row is marked restricted. These only narrow when a write happens.
- **O-2:** `--take-over` also marks every started worker as abandoned and removes its pointer files (`scripts/lib/workers.py:599-616`). The text names only the stub restore and the lock move.
- **N items:** I covered four wording points.
  - `--status` strips group and other permissions from everything under the run folder, not only the folder.
  - Two edge cases print no `dir=` line.
  - The driver itself accepts `--amend --config <other file>`, so "(not another file)" holds only for the command form.
  - The gh wrapper allows `gh pr list` and `gh pr view` reads, though no caller uses them.

I did not open `brief.py`, `render.py`, `tables.py`, `keys.py`, `snapshot.py`, `journal.py` or `ledger.py`. I read `gh.py` only in part (lines 96-225 and 560-775).
