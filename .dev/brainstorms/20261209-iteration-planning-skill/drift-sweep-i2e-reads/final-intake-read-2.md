sha256 of the file the reader was given: c57fe313b6a3636f23f1c096a7faec2ed1d9cecca6976d36ff476195f426e7cc
reader prompt: ./artifacts/reader-prompts/final-intake-read-2.md

(The "what held" list is shortened; disagreements, notes and not-verified lists are verbatim.)

## Disagreements (A and O)

No A findings. No sentence states something the code contradicts.

**O1: `E-ITER-REPO-REFUSED` has a cause the text does not name.**
- Text, step 3: "The owner must be the configured organization, and a repository that is the fork parent of another configured one is refused (both are `E-ITER-REPO-REFUSED`, exit 4)". The Stops line lists the bare code.
- Code: `lib/gh.py:110-127`, in `validate`. It runs on every gh call, including intake's reads. It raises `E-ITER-REPO-REFUSED` (exit 4) for three other conditions:
  - the `{owner}`/`{repo}` placeholder form;
  - `://`, `--hostname` or `GH_HOST`;
  - any argument text containing "orca", checked on the whole joined argument string with `.lower()`.
- Effect: the `?ref=<branch>` of the identity-file read, the daily branch in the approvers read, and the trigger-label path all go through this check (`intake.py:336-341`, `374-376`, `509`). A default branch, daily branch or label whose name contains "orca" in any case therefore stops intake with this code.
- The text reads as if owner and fork parent are the only causes. It is not marked complete. Graded low.

## Notes (N)

- N1: step numbers do not match read order. Text: step 5 is the review-engine check and step 7 includes "the organization's Approved field". Code: `gather` runs `read_org_fields` and `resolve_release` at `intake.py:471-472`, before `check_review_engine` at `intake.py:473`. `read_org_fields` has no condition on a watched repository or a `release` object. A non-404 failure of the `orgs/<org>/issue-fields` read stops intake with `E-ITER-GH-READ`, even with no watched repository, before the engine check. If both fail, the reader sees `E-ITER-GH-READ` rather than `E-ITER-NO-REVIEW-ENGINE`. The stop condition the text states is correct.
- N2: step 8 lists only files. Code: `state.create_run` (`state.py:137-138`) also makes `receipts/`, `tmp/`, `backup/` and `guard/`. "The four files above" in "Ends when" still matches `ends_0` (`state.py:775-779`).

## What held (shortened)

Opening paragraph (flags, default team file, `--run` with no `--config` incl. a run with no `facts.json`, `--config` wins, `--session-model`, run root, a wait still creates the folder); step 1 (every listed refusal and the "not complete" examples; error codes; printed message carries no key path); steps 2 to 8; result line keys and order; Waits and changes (the wait line, `ruling add` flags, approver-only, `--amend` behaviour incl. no changed key, refused keys, `dir=` and the intake stop, `--session`, `worker --take-over`); Ends when; Stops (every listed code has a source; `E-ITER-USAGE` exit 1 for a `TablesError`; no block for `E-ITER-USAGE` and the wait codes).

## Not verified, not read

- `--resume <run-id>`: finding `<run root>/<run-id>`, `--config` refused with `--resume`, an unknown id giving `E-ITER-RUN-NOT-FOUND`. There is no `--resume` in `iterplan.py` or `lib`; it belongs to the command layer, outside the code given. Only the default run-root string matches (`config.py:21`).
- "The shipped example refused as it stands" (example file not opened). Placeholder refusal exists at `config.py:227-229`.
- "gate G1" and the content of `refs/return-contract.md`.
- The `record.md` template body, and `tsv-schemas.json`.
- "every file in it is private to the owner" for files written by workers rather than the driver.
- The `E-ITER-RULING-INVALID` path inside `--amend`; not listed in Stops; the reader could not construct a way for `amend` to trigger it.
- Not read: `lib/keys.py`.
