sha256 of the file the reader was given: ffd4e6f7c6c42713d816ca0f149fafa5b140b109d6b904cefa72803de2ef1a79
reader prompt: ./artifacts/reader-prompts/guide-read-4.md

The read found no sentence the code contradicts, one mild omission and four wording-level notes. I sent the full report to team-lead by message. Nothing was edited or run.

**Omission (O1).** Line 469 says the apply step "writes the rows in order and reads each back". That reads as every plan row being written. The code skips more than that:
- Rows of a kind the approval line dropped with `without` are not run.
- Rows of a kind the team file's `writes` switch turned off are not run.
- A row already at its planned value, left alone, drifted, closed or restricted is not written.

The team file's `writes` switch is not named anywhere in the section.

**Notes.**
- **Run folder in the result line.** Line 487 says every built verb with a run prints `dir=`. A `status --run <dir> --stop <wait code or no-block code>` call returns before the run is opened, so it prints no `dir=`.
- **Not-built waves.** Line 469 says the run records "wave <n> not built in this version" and ends `partial`. The record line exists only for waves 8 and 12. The refresh forms print a message and exit 2, and `partial` holds only when the run is not stopped.
- **Review rounds.** Line 469 says "up to three rounds" twice. The number comes from the review ledger, which the shared review engine creates with a default of 3. A ledger made with another cap gives another count.
- **Worker file.** Line 469 says the worker agent can "only read and fill one stub file". The agent's tools are exactly Read, Grep, Glob and Edit, and every built verb registers one stub per worker. I did not read the guard script that confines it, so the "one stub file" limit is unverified.

**Held.** Every other sentence matched the code. I checked the following:
- the team file default and the example file being refused;
- the approval line form and its order;
- the plan-review-at-cap rule and the `E-ITER-REVIEW-STALE` case;
- the full list of refusals before any write in `apply --approved`;
- the `ready-check` rules;
- the `--iteration` default and its error;
- the `--resume`, `--take-over`, `--amend-config` and `--status` rows, including the no-`HOME` case and the config-invalid stop;
- the run folder naming and the `E-ITER-RUN-LOCKED` case;
- the nine result keys and the one `DECISION NEEDED` line.

The message lists the code location for each.

**Not checkable or not read.**
- The usage-block rules, the `--config`-with-`--resume` refusal, the version availability and the no-`--unattended` statement have no driver code.
- I did not read the guard script, the agent file or the internals of `snapshot.py`, `cards.py`, `links.py`, `themes.py`, `selection.py`, `assignment.py` and `writeplan.py`. I also skipped `journal.py`, `planrecord.py`, `mapcheck.py`, `keys.py` and `render.py`. The section depends on them only for file names, which match.

| Status | Result |
|---|---|
| DONE | Read lines 463-509 of `docs/user-guide/commands.md` against the driver and its libraries. Sent the full report to team-lead. |
| NEXT | None from me. Team-lead decides whether to fix the O1 omission. |
