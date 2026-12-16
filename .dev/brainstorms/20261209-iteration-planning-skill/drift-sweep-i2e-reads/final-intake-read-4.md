sha256 of the file the reader was given: 74b0fbd721cc287f540a85e23913af77a9625290b2b2fe8dd71fd890214fe336
reader prompt: ./artifacts/reader-prompts/final-intake-read-4.md

(The "what held" list is shortened; disagreements, notes and not-verified lists are verbatim.)

Reader: two disagreements (one A, one O), several wording notes, one thing it could not verify.

## Disagreements

**A-1. The Stops paragraph says all five gh-check texts stop the run for a default branch, daily branch or trigger label.**
- Text: "In intake this stops the run, under this code, when the default branch of an in-scope repository, or the daily branch or the trigger label of a watched repository, holds any of those texts."
- Those texts are `://`, `--hostname`, `GH_HOST`, a placeholder form such as `{owner}`, and the letters `orca`.
- Code: `intake.py:335` builds the identity and branch paths with `quote(default_branch, safe="")`. `intake.py:373` builds the approvers-folder path with `quote(daily, safe="")`. `intake.py:509` builds the label path with `quote(label, safe='')`. These paths are built before `gh.py:105-127` (`validate`) sees them.
- `quote` with `safe=""` percent-encodes `:`, `/`, `{` and `}`. So `://`, `{owner}`/`{repo}` and `:owner`/`:repo` never reach the check as text. A branch or label named `{owner}` is not refused under this code.
- Only `--hostname`, `GH_HOST` and `orca` (any case) survive the encoding and trigger `E-ITER-REPO-REFUSED`.
- The earlier sentence in the same paragraph, which lists what `validate` checks, is correct. The intake-specific sentence reads as the whole rule (COMPLETE-CLAIMING).

**O-1. The Approved-field read is described as part of the per-watched-repository step, but it always runs.**
- Text, step 7: "For each watched repository, read the watcher facts and the approver rule: … the organization's Approved field with the configured option".
- Code: `intake.py:471` calls `read_org_fields` unconditionally in `gather`, before `resolve_release` at `:472`. The read is `api_json_optional("orgs/<org>/issue-fields")` at `:228`.
- With no watched repository and no `release` object, any non-404 failure of that read still stops intake with `E-ITER-GH-READ` (exit 3).
- The text does list "the organization's issue fields" among the unwrapped 404-accepting reads. It does not say the read happens regardless of watched repositories.

## Notes (wording only)

- N-1, step order. In `gather` the org issue-fields read (`intake.py:471`) and the release-name resolution (`:472`) come before `check_review_engine` (`:473`). The numbered text puts the review engine (step 5) before those watcher reads (step 7). Only which of two stops shows first changes.
- N-2, step 5, "lists `merge`, `ledger` and `fixcheck`". The code does a substring test (`intake.py:315`: `s not in helped.stdout`), so it is not a word-level listing. It also requires the help return code to be 0 (`:316`).
- N-3, step 8. `create_run` (`state.py:137-138`) also makes the folders `receipts`, `tmp`, `backup` and `guard`. "The four files above" is correct against `ends_0` (`state.py:775-779`).
- N-4, "between straight or curly double quotes". `RE_QUOTE` (`rulings.py:29`) is `["“][^"”]{3,}["”]`. An opening straight quote can pair with a closing curly one. The span may contain a left curly quote but not a straight or right-curly one.
- N-5, step 3, "full name, node id, default branch". `read_repositories` (`intake.py:121-130`) also records `private`, `fork`, `fork_parent` and `push`. The text names the fork parent and the writer's access separately.
- N-6, step 4. An Iteration field that is missing gives the same `E-ITER-PROJECT-FIELD` as one of the wrong type (`intake.py:186-193`). The text says only "not an iteration field".
- N-7, intro flag list. The signature `intake [--config] [--iteration] [--session-model]` omits `--run`, `--amend` and `--session`. The later sections cover them.

## What held (shortened)

Step 1 (every refusal, no key path in the printed message, default path, size limit, pointer rules, the "not complete" list, `team.example.json` refused as it stands); steps 2 to 8; result line and order; Waits and changes (wait line, `ruling add` flags, `--by`, the quote refusal with exit 4, every `--amend` rule, refused keys, rerun rewrites `facts.json`, run root default, `dir=`, a not-built verb, the session rule, `worker --take-over`); Ends when; Stops (every code and exit code, the `E-ITER-USAGE` cases, `status --stop` blocks and the wait line for `E-ITER-ROLE-UNRESOLVED`, the `gh.py` check set, a repository name holding any of those giving `E-ITER-REPO-UNREADABLE` exit 3).

## Not verified

- `--resume`: not in any listed code (the id-to-folder lookup, the `--config` refusal with `--resume`, the unknown-id behaviour live elsewhere). Confirmed only the run-root default and relative `run_root` handling (`config.py:21,528`, `intake.py:633`) and that `open_run` raises `E-ITER-RUN-NOT-FOUND` (`state.py:109-116`).
- "An `intake` call that stops prints no `run=` or `dir=` even for an existing run." `iterplan.py:605` assigns `run = existing` before `intake.amend`, `write_facts` and `ensure_unbuilt_lines` run. A known error raised there would reach `res.run = run` (`:610-613`) and `_main` (`:408-409`, `:418`) would then print `run=`/`dir=` and write a receipt. The reader found no known error that can occur there, so it could not show the text is wrong in practice.
- Gate G1 and the contents of `refs/return-contract.md`.
- `tsv-schemas.json`: the "not a table the reader accepts" cases were checked only through `tables.read`.
