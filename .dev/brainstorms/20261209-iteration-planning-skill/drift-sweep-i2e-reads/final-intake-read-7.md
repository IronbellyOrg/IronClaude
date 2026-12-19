sha256 of the file the reader was given: eb5a2f045d0a58bc1ff942d03080ecc528ebfd542bb23f4c5892401706b40e4b
reader prompt: ./artifacts/reader-prompts/final-intake-read-7.md (read after the size-number fix of line 18; reader final-intake-read-7)

(The "what held" list is shortened; disagreements, notes and not-verified lists are verbatim.)

Result: no A (text states something wrong), 2 O (omissions), 3 N (wording only).

O1. Step 8 reads as the full list of what the new run folder holds, but it leaves out four folders.
- Text: "Make the run folder: `config.lock.json` (...), `facts.json`, `record.md` (...), `state.json` and the run lock."
- Code: create_run also makes the folders receipts, tmp, backup and guard (lib/state.py:137-138). The verb's receipt is written into receipts after the run is made (iterplan.py:281-306).
- Consequence: an enumeration that reads as complete. No condition a reader acts on changes. The "four files" in "Ends when" match ends_0 (lib/state.py:775-779).

O2. The `--amend` sentence names three effects and leaves out two others when a key did change.
- Text: "It records one `config-change` ruling per changed top-level key, backs up the old `config.lock.json`, and marks stale ..."
- Code: after the backup, amend replaces config.lock.json with the new file's bytes (lib/intake.py:703). It then moves the config baseline in state.json (reset_config_baseline, lib/intake.py:704; lib/state.py:708-713).
- The next sentence (config.lock.json "as it was" when nothing changed) implies the replacement. The baseline move is not stated anywhere. This reads as a complete list of effects. The baseline move only matters once a worker wave has recorded install hashes.

N1. Step order in the text differs from the order in code. The text puts the review-engine check (step 5) before the organization issue-fields read (step 7) and before the watcher-name resolution. In gather the order is read_org_fields, resolve_release, then check_review_engine (lib/intake.py:471-473). The text never says the steps run in numbered order. It matters only for which stop code shows when two things fail.

N2. Result-line order. The text lists `run=` and `dir=` and then adds `config_changes` and `unresolved_roles` in a parenthesis. The real line carries config_changes and unresolved_roles before run= and dir=, because the driver adds run and dir last with setdefault (iterplan.py:615-640, iterplan.py:410-415).

N3. Step 5 words ("runs", "lists") are looser than the checks. The code requires the superclaude executable on PATH, a --version exit code of 0, and a `review --help` exit code of 0. Each of merge, ledger and fixcheck must appear as a substring of the help text. Each call has a 60-second limit (lib/intake.py:287-325). The condition the text states is a subset of these, so no reader's action changes.

WHAT HELD (shortened): the opening paragraph (verb form, flags, run-folder placement, default team file, recorded-file precedence, session-model chain); steps 1 to 7 (config refusals, auth, repository checks and their exits, Project and iteration, review engine command, roles and branch resolution, watcher-ready conditions, the 404-accepting reads and E-ITER-GH-READ); step 8 folder name, umask and tightening; the result-line fields; the wait line; ruling add flags and RE_QUOTE; the plain `intake --run` refusal; amend refusals and the no-change amend; dir= and run= absence on early stops; the Ends when and Stops lists; the gh refusal list and which values are percent-encoded.

NOT VERIFIED (no code in the reader's list): the `--resume <run-id>` flag (the driver has no such flag; the unknown-id error holds); "the shipped example refused as it stands" (mechanism holds, example file not read); "Gate G1: config, access and branch roles" and the contents of the refs/return-contract.md block.

NOT READ: .dev/, tests/, design or planning documents, the command file, refs/return-contract.md, the shipped example config. Read beyond the list only for sentences that name them: data/release-pieces.json, four entries of data/error-codes.json, templates/record.md (placeholder lines), lib/closeout.py (NO_BLOCK, WAIT_CODES, prints_block).
