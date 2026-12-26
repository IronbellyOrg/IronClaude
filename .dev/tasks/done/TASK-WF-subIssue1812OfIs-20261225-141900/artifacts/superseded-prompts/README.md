# Superseded reviewer prompts

The first final review of this package (ledger `progress.md` line 19, the line that starts `FINAL: issues evidence=./artifacts/retries/T3/prompt-2-1.md:732`) flagged six saved reviewer prompts. Each held sentences written by the builder inside a slot of the reviewer template (a "Context from the builder" block after the diff, or builder statements after the list of locations to re-check). The template allows only the diff, the codegraph block, reviewer finding lines and probe hit locations there.

Each file was moved here unchanged. The task's review was run again with a prompt that holds only the template and its slot sources, and the task's `complete` line was appended again after that `FINAL:` line.

| Moved file | Old path | Replacing prompt |
|---|---|---|
| `T3-prompt-2-1.md` | `./artifacts/retries/T3/prompt-2-1.md` | `./artifacts/retries/T3/prompt-2-2.md` |
| `T6-prompt-1-1.md` | `./artifacts/retries/T6/prompt-1-1.md` | `./artifacts/retries/T6/prompt-1-2.md` |
| `T6-prompt-2-1.md` | `./artifacts/retries/T6/prompt-2-1.md` | `./artifacts/retries/T6/prompt-2-2.md`, then `./artifacts/retries/T6/prompt-2-3.md` |
| `T7-prompt-1-1.md` | `./artifacts/retries/T7/prompt-1-1.md` | `./artifacts/retries/T7/prompt-1-2.md` |
| `T7-prompt-2-1.md` | `./artifacts/retries/T7/prompt-2-1.md` | `./artifacts/retries/T7/prompt-2-2.md` |
| `T8-prompt-2-1.md` | `./artifacts/retries/T8/prompt-2-1.md` | `./artifacts/retries/T8/prompt-2-2.md`, then `./artifacts/retries/T8/prompt-2-3.md` |

Results of the repeated reviews:

- Task 3 (`prompt-2-2.md`), Task 7 (`prompt-1-2.md`, `prompt-2-2.md`), Task 6 (`prompt-1-2.md`) and Task 8 (`prompt-2-2.md`): every acceptance criterion met, no blocking finding; the notes are in each task's `notes.md`.
- Task 6 (`prompt-2-2.md`): one blocking finding, a false sentence in the documentation text of `ModelPoolTooSmallError` in `src/superclaude/cli/swarm/commands.py` (it said the first checks do not reduce a job written for the practice transport). The record is `./artifacts/retries/T6/review-2.md`. The sentence was reworded (no behaviour change) and the review was run again with `prompt-2-3.md`: no blocking finding.
- Task 8 (`prompt-2-3.md`): run again because two notes of `prompt-2-2.md` led to one added clause in each of the two document lines; no blocking finding.

The files `review-1.md` in the folders of Tasks 3, 6, 7 and 8 were written during this recovery, from the saved replies of the first reviews; the first reviews themselves ran when each task was built.
