sha256 of the file the reader was given: c20452eed276243c3563df82f98f8abdd225853c866e364a3386abcd2cc7cb1e
reader prompt: ./artifacts/reader-prompts/final-intake-read-8.md (reader final-intake-read-8; read after edit 8)

(The "what held" list is shortened to its headings; disagreements, notes and not-verified lists are verbatim.)

READ 8 REPORT: refs/intake.md against the intake code. Result: 0 A, 0 O, 3 N.

DISAGREEMENTS (A and O): none. The reader read the whole function each sentence names, not only the cited lines.

NOTES (N, wording only)
N1. Step order versus code order. Text: step 5 (review engine check) comes before step 7, which says "The organization's issue fields are read in every run". Code: intake.py:471 (read_org_fields) runs before intake.py:473 (check_review_engine). The text claims an order only for step 3's per-repository checks, so no condition changes. It matters only if both reads fail in one run: then E-ITER-GH-READ comes out, not E-ITER-NO-REVIEW-ENGINE.
N2. The general 404 sentence is wider than the code. Text: "A read that accepts a 404 as an answer (...) is not wrapped". Code: the per-list-file read accepts a 404 (api_json_optional) but is wrapped, intake.py:392-396. The parenthesis does not list those reads, and the text says a few sentences earlier "a list that cannot be read is skipped, not a stop". No reader would act wrongly.
N3. "it records nothing" for a no-change --amend. Text: "it records nothing, backs up nothing and leaves config.lock.json as it was". Code: amend returns [] at intake.py:688-689, so no rulings, no backup, no lock rewrite. That part is exact. The call still rewrites facts.json (iterplan.py:608) and the driver still logs a record line and a receipt (_finish, iterplan.py:281-306). facts.json config.sha256 then holds the edited file's hash while config.lock.json keeps the old bytes. The text states the facts.json rewrite in the last sentence of that bullet.
Code message, not a text disagreement: the E-ITER-GH-AUTH message at intake.py:57 says "or lacks a scope this skill needs". The text correctly says no scope is checked; only `gh auth status` success is tested (intake.py:53-59, gh.py:353-358).

WHAT I COMPARED AND FOUND EQUAL (headings): first paragraph and run opening (flags, config path choice, --session-model, run_root default and relative path, nothing written before the reads pass, a wait still makes the folder); step 1 (MISSING versus INVALID, exit 2, every listed refusal at its line of config.py, the "not complete" list); step 2 (auth exit 4, writer compare); step 3 (order of repository checks, exits 3 and 4); step 4 (Project field and iteration pick); step 5 (review engine command and subcommands); step 6 (roles, identity file, branches map, the last ruling wins); step 7 (approver rule order, watcher readiness, the 404-accepting reads, the unwrapped listing of the approvers folder, access and milestones); step 8 (files and the folders receipts, tmp, backup and guard, the name, the umask and tightening); the result line; waits and ruling add flags; the amend rules (one ruling per changed key, backup, lock rewrite, baseline move only when state["install"] is set, no-change edit, refused keys and repository changes, staleness); dir= and run= rules; session id rule; Ends when and Stops (the four files, the stop codes and their exits, NO_BLOCK and WAIT_CODES, the gh refusal list and which values are percent-encoded).

NOT VERIFIED
- The --resume <run-id> bullet: the flag, "--config is refused with --resume", and the command's handling of an unknown id. That is command-file behaviour, outside the code the reader was given. open_run gives E-ITER-RUN-NOT-FOUND for a missing --run folder (confirmed).
- refs/return-contract.md, the definition of gate G1, and the shipped example team file ("refused as it stands"). Only placeholders being refused was confirmed (config.py:47-49, 227-229).

NOT READ
- .dev/, tests/ and any design or planning document (as instructed).
- closeout.py beyond NO_BLOCK, WAIT_CODES and prints_block; workers.abandon_started; the other verbs of iterplan.py.
- error-codes.json beyond the code and exit lines grepped.
