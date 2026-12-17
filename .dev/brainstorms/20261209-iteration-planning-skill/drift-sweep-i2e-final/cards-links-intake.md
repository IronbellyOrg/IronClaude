# Task 11 final reads: cards-links-intake

Pin file: /tmp/i2e/pins-cards-links-intake.md

## Final read: cards

Text: `src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md`. Given sha256 at the start (verified against ledger edit 12): 08dea3dcc88cc827d1b7eea415e77438ca3b06bace587ad09bf011bf7ea855c4.

Code read: `scripts/lib/cards.py` (`read_comments`, `parse_cards`, `check_card`, `batches`), `scripts/lib/workers.py` (`preflight`, `start_wave`, `register_worker`, `reset_wave`, end check), `scripts/lib/gh.py` (`Gh.validate`, `read`), `scripts/lib/state.py` (`ends_2`, `_ok`, `check_overwrite`), `scripts/lib/render.py` (`untrusted_title`, `drop_controls`), `scripts/lib/config.py` (`RE_REPO`), `scripts/iterplan.py` (`_prepare`, `_check_cards`, `_worker`, `_finish`, `_main`).

Carried leads:
- The end check does not compare some files (already stated): does not change the text. `workers.py:42-43` and `:222-224` give the not-compared list and it equals the list in step 2 of the worker loop (final reads 1 to 3 each found the two lists equal). Nothing to change.
- The `ends_2` batch-file case: does not change what a reader would do. `state.py:792-796` takes `cards/batch-*.md` by glob (not by `manifest.tsv`) and the text already says "every `cards/batch-*.md`". A batch file that is not named in the manifest is read by `ends_2` but not judged by `check cards`. The text names the glob, so it is not changed. Recorded here.

Events:
- final read 1: file sha256 given 08dea3dcc88cc827d1b7eea415e77438ca3b06bace587ad09bf011bf7ea855c4, reported 2 (A=0, O=2, N=9), held 2, changed: the characters the neutral line drops, and `E-ITER-REPO-REFUSED` from the comment reads of `prepare`.
  - O1 HOLDS. Text, step 3: "control characters dropped". Code `render.py:36-43`, `:58-66`: drops Cc, Cf, Cs, Co, Zl and Zp, not only control characters. The text said control characters only; now an added sentence names the other kinds (the pinned sentence is kept unchanged).
  - O2 HOLDS. Text, last paragraph: the Left-out list as the set of other codes. Code `gh.py:116-127` (`Gh.validate`), `cards.py:62-67` (`read_comments`), `config.py:39` (`RE_REPO`): a repository name with `orca` in any case makes the comment read fail with `E-ITER-REPO-REFUSED`, exit 4. The text did not name it; an added sentence does.
- edit 1 (sha256 c386b6df96c657523db56b9555129fdc7d0e8a873837744d044b7daafed6298d)
- final read 2: file sha256 given c386b6df96c657523db56b9555129fdc7d0e8a873837744d044b7daafed6298d, reported 1 (A=0, O=1, N=2), held 1, changed: the added `E-ITER-REPO-REFUSED` sentence.
  - O-1 HOLDS. Text, the added sentence: names only `orca`. Code `gh.py:116-121`: `--hostname` and `GH_HOST` in the call text are refused the same way and `RE_REPO` (`config.py:39`) lets a repository name hold them. The text said only `orca`; now it names all three.
- edit 2 (sha256 9f3082ee2fee93577b793dc557fdeacba1b3ceaea092ade97f71fdffd50e0060)
- final read 3: file sha256 given 9f3082ee2fee93577b793dc557fdeacba1b3ceaea092ade97f71fdffd50e0060, reported 0 (A=0, O=0, N=4), held 0, changed: nothing.

LAST READ: final read 3, 0 disagreements that hold. Order of events at the end: last edit (edit 2, sha256 9f3082ee2fee93577b793dc557fdeacba1b3ceaea092ade97f71fdffd50e0060), then last read (final read 3), then no further edit of the text.

LEFT: none for the text. Observations not claimed in the text and not changed: `worker --end-check` accepts `--root` and ignores it (reader note); a zero-byte `manifest.tsv` (which `prepare` never writes) would show as `E-ITER-USAGE` exit 1 and not "run prepare first". Pin file: `/tmp/i2e/pins-cards-links-intake.md` (cards: two new unpinned phrases, the second one is the reworded one of edit 2; no old pin broken).

## Final read: links

Text: `src/superclaude/skills/sc-iteration-plan-protocol/refs/links.md`. Given sha256 at the start (verified against ledger edit 4): aa6085e1d858dbd85cedbc905617414ca9dfc237f0ff08f4a02952c7e42281cc.

Code read: `scripts/lib/links.py` (`candidate_pairs`, `make_slices`, `parse_report`, `parse_adjustment`, `check_pair`, `check_slices`, `plan_rows`, `apply_links`, `repeat_safe`), `scripts/lib/state.py` (`ends_4`, `check_overwrite`), `scripts/lib/qa.py`, `scripts/lib/review.py` (`ledger_gate`, `loop_state`), `scripts/lib/workers.py`, `scripts/lib/cards.py`, `scripts/lib/gh.py`, `scripts/iterplan.py` (`_pairs`, `_no_pairs`, `_check_links`, `_apply_links`, `_qa_round`, `_main`).

Carried leads:
- `SKILL.md:94` names gates G4 and G5 for wave 4, `links.md` names only G5 for the ledger test: `links.md` is right, nothing to change. `review.py:324` (`ledger_gate` docstring) says "G5 and G10"; no code defines or reads a G4, and `SKILL.md:106` says so (the checks of `check links` ok and `apply links --dry-run` changing no file are part of the Ends when cell of wave 4). Recorded, no change.

Events:
- final read 1: file sha256 given aa6085e1d858dbd85cedbc905617414ca9dfc237f0ff08f4a02952c7e42281cc, reported 1 (A=0, O=1, N=4), held 1, changed: the no-pair case needs no `slices.tsv`.
  - O-1 HOLDS. Text, step 1 and step 4: "With no pair it records `no-pairs` ..." and "With no pair, `check links` and `apply links` return ok ...". Code `iterplan.py:1265-1274` (the no-pair branch does not remove `slices.tsv`, stubs or worker rows), `iterplan.py:1378-1382` (`_no_pairs` needs no `slices.tsv`), `state.py:812-816` (`ends_4`). The text read as the whole rule; now it says the no-pair case holds only while there is no `slices.tsv`.
- edit 1 (sha256 71ae0347b930f28fd82782e7806db67aec0b2037800d3dc54f6d0912848c501e)
- final read 2: file sha256 given 71ae0347b930f28fd82782e7806db67aec0b2037800d3dc54f6d0912848c501e, reported 2 (A=0, O=2, N=2), held 2, changed: what an old `slices.tsv` does after a no-pair call, and the one indented line of an adjustment.
  - O1 HOLDS. Text, the sentence added after read 1: old slices are judged "as usual". Code `iterplan.py:1265-1268` (the no-pair call empties `plan/pairs.tsv`), `links.py:297, 327-331` (`want` comes from `pairs.tsv`, so a filled old report fails: its PAIR blocks are not the slice's pairs), `links.py:428-429` (`repeat_safe` false), `state.py:821` (`ends_4` false). The text said "as usual"; now it says they fail with exit 1 and the wave does not end.
  - O2 HOLDS. Text, step 3: "text that starts on an indented line after the form's colon passes". Code `links.py:219-221` (continuation lines joined with a newline), `:233-248` (`re.fullmatch` with `.+`, no DOTALL). Run by me with `uv run python`: `confirmed:\ntext` parses, `confirmed:\ntext1\ntext2` does not. Now the text says only one indented line can follow the colon (the pinned sentence is kept unchanged).
- edit 2 (sha256 d8214ba5f0ce8d9e3a6bb0fa48f647ea906f179c733b121e1983c9298d4554b4)
- final read 3: file sha256 given d8214ba5f0ce8d9e3a6bb0fa48f647ea906f179c733b121e1983c9298d4554b4, reported 0 (A=0, O=0, N=3), held 0, changed: nothing.

LAST READ: final read 3, 0 disagreements that hold. Order of events at the end: last edit (edit 2, sha256 d8214ba5f0ce8d9e3a6bb0fa48f647ea906f179c733b121e1983c9298d4554b4), then last read (final read 3), then no further edit of the text.

LEFT: none for the text. Observations not claimed in the text and not changed: the text shows `pairs --root <checkout>` and `worker --wave 4 --end-check --root <checkout>` without `--run` (shorthand; every verb of this wave needs `--run`, exit 2 otherwise); a card or report line is cut at `cap - 3` characters plus three dots (reader note). Pin file: `/tmp/i2e/pins-cards-links-intake.md` (links: use the rewritten phrases of the second links block; no old pin broken).

## Final read: intake

Text: `src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md`. Given sha256 at the start (verified against ledger edit 3): 1e29d77f3e0ae72515d2a0d24b53737dd8e057a303cc178988d98f45b8721a4f.

Code read: `scripts/lib/intake.py` (`gather`, `read_repositories`, `read_org_fields`, `read_identity`, `approver_rule`, `people_access`, `write_new_run`, `amend`, `config_diff`), `scripts/lib/config.py` (`_read_json`, `load`, `validate` and the helpers `_bad`, `_obj`, `_str`, `_int`, `_bool`, `_list`, `_pat`), `scripts/lib/state.py` (`create_run`, `open_run`, `hold`, `ends_0`), `scripts/lib/gh.py` (`Gh.validate`, `read`), `scripts/lib/rulings.py` (`add`, `RE_QUOTE`), `scripts/lib/branches.py`, `scripts/lib/tables.py`, `scripts/iterplan.py` (`_intake`, `_main`, `session_id`, `_error_result`).

Carried leads:
- The text says `_read_json`, `load` and `validate` in `lib/config.py` hold every refusal, but the helpers `_obj`, `_str`, `_int` and `_pat` raise too (called only from `validate`): HOLDS, and it matters (the sentence said "hold every refusal" and was pinned). `config.py:168-217` shows `_bad` called by `_obj`, `_str`, `_int`, `_bool`, `_list` and `_pat`; all are called only inside `validate` (`config.py:230-548`). Changed: the sentence now says the three functions "with the small checks they call (`_obj`, `_str`, `_int`, `_bool`, `_list`, `_pat`)" hold every refusal. This broke one pin (see the pin file).

Events:
- edit 1 (sha256 39e121690f31b1fc3f82289ecc1c9606f6a1d135d460843174bc41b1f0cef96f) (the carried lead above)
- final read 1: file sha256 given 39e121690f31b1fc3f82289ecc1c9606f6a1d135d460843174bc41b1f0cef96f, reported 3 (A=1, O=2, N=6), held 3, changed: the `dir=` sentence, the session sentence, the team file when a run has no `facts.json`.
  - A1 HOLDS. Text line 20: "Every built verb that has a run prints the absolute run folder as `dir=`". Code `iterplan.py:556` (`run = None`), `:610-613` (`res.run = run`), `:411-415`: a stop of `intake --run` before the run is taken in prints no `run=` or `dir=`, even for an existing run. The text said every built verb; now it names the exception.
  - O1 HOLDS. Text: "held by another session" and "A second session adds `worker --take-over`". Code `iterplan.py:240-242` (`session_id`), `state.py:179-192` (`hold`): the session is `--session`, else `ITERPLAN_SESSION`, else the word `session`. Changed: one sentence after the take-over sentence (the RUN-LOCKED sentence is pinned and left as it was).
  - O2 HOLDS. Text line 3: "it is the file recorded in the run". Code `iterplan.py:564-575`, `intake.py:625-640` (`facts.json` is written last): with no `facts.json` the recorded file is none and `config.load(None)` takes the install default. Changed: one sentence.
- edit 2 (sha256 c57fe313b6a3636f23f1c096a7faec2ed1d9cecca6976d36ff476195f426e7cc)
- final read 2: file sha256 given c57fe313b6a3636f23f1c096a7faec2ed1d9cecca6976d36ff476195f426e7cc, reported 1 (A=0, O=1, N=2), held 1, changed: `E-ITER-REPO-REFUSED` has more causes.
  - O1 HOLDS. Text, step 3 and Stops: owner and fork parent as the causes. Code `gh.py:110-127` (`Gh.validate`, on every call): `://`, `--hostname`, `GH_HOST`, the placeholder forms and `orca` in any case also give `E-ITER-REPO-REFUSED`, exit 4. Changed: one sentence in the Stops paragraph.
- edit 3 (sha256 0ce0aed1c3299d71297e80f50c7fe6dd79dc822ad9594fd012b6a5f93126b113)
- final read 3: file sha256 given 0ce0aed1c3299d71297e80f50c7fe6dd79dc822ad9594fd012b6a5f93126b113, reported 3 (A=1, O=2, N=2), held 3, changed: where the `orca` stop applies and which code a repository name gives, the length of the approver's quoted words.
  - A1 HOLDS. Text: a repository name holding `orca` stops intake with `E-ITER-REPO-REFUSED`. Code `intake.py:86-94` (`read_repositories`): the repository read turns every `GhError` into `E-ITER-REPO-UNREADABLE`, exit 3. Changed.
  - O2 HOLDS. Text: the four values named without where they are read. Code `intake.py:478-482`, `:501-511`: the default branch counts only for an in-scope repository, the daily branch and trigger label only for a watched one. Changed.
  - O3 HOLDS. Text: the approver's words "in double quotes". Code `rulings.py:29` (`RE_QUOTE`), `:253-254`: at least 3 characters between straight or curly double quotes, else `E-ITER-RULING-INVALID` with exit 4. Changed: one sentence.
- edit 4 (sha256 74b0fbd721cc287f540a85e23913af77a9625290b2b2fe8dd71fd890214fe336)
- final read 4: file sha256 given 74b0fbd721cc287f540a85e23913af77a9625290b2b2fe8dd71fd890214fe336, reported 2 (A=1, O=1, N=7), held 2, changed: the texts that reach the `gh` check after encoding, the organization fields read.
  - A-1 HOLDS. Text: any of the five texts in a branch or label stops the run. Code `intake.py:335`, `:373`, `:509`: the default branch, daily branch and trigger label go through `quote(..., safe="")`, so `://` and the placeholders are encoded away and only `orca`, `--hostname` and `GH_HOST` reach the check. Changed.
  - O-1 HOLDS. Text, step 7: the Approved field is read as part of the watched-repository step. Code `intake.py:471`: `read_org_fields` runs in every run, and a non-404 failure stops intake with `E-ITER-GH-READ`. Changed: one sentence.
- edit 5 (sha256 c0eec552acb57b7baa3e564e186f4e8c2d7c064b2ab82b8c7784f83c6dd468a4)
- final read 5: file sha256 given c0eec552acb57b7baa3e564e186f4e8c2d7c064b2ab82b8c7784f83c6dd468a4, reported 1 (A=0, O=1, N=5), held 1, changed: the values that reach the `gh` check are no longer listed as the whole set.
  - O-1 HOLDS. Text: "the values that can hold such text are" (a closed list). Code `intake.py:427` (person login in `collaborators/<login>/permission`, not encoded), `:393` (approvers list file path, not encoded), `:437-438` and `:395-396` (a refusal there is caught: access `unknown`, list unread). Changed: the sentence says "include" and names these two caught cases.
- edit 6 (sha256 cc25e0e3ac7bc4f10a52378790caef560b0f14c8698274653488c2771cf2c617)
- final read 6: file sha256 given cc25e0e3ac7bc4f10a52378790caef560b0f14c8698274653488c2771cf2c617, reported 1 (A=0, O=1, N=4), held 0, changed: nothing.
  - O-1 DOES NOT HOLD (my judgment, the reader itself graded it closer to N). Text, step 7: "A read that accepts a 404 as an answer (the organization's issue fields, the identity file and the branch it is read from, the approvers folder and the trigger label) is not wrapped". Reader's point: the approvers list-file reads (`intake.py:392-396`) also accept a 404 and are wrapped. The parenthesis names the reads exactly and does not include the list files; the same step says just before it "a list that cannot be read is skipped, not a stop". No condition a reader would act on is missing. Not changed.

LAST READ: final read 6, 0 disagreements that hold (one report judged not to hold, reason above). Order of events at the end: last edit (edit 6, sha256 cc25e0e3ac7bc4f10a52378790caef560b0f14c8698274653488c2771cf2c617), then last read (final read 6), then no further edit of the text. Reads 1 to 5 each held something; read 6 held nothing, so the five-reads exception was not needed.

LEFT: none for the text. Open code questions: none new (the earlier one on `intake --amend` against a plain `intake --run` for a whitespace-only edit stays in the earlier ledger section). Observations not claimed in the text and not changed: the code's own `E-ITER-GH-AUTH` message mentions "a scope this skill needs" (`intake.py:57`) while only `gh auth status` exit status is tested (the text says no scope is checked, which is right); in `gather` the organization fields read and the release resolution run before the review engine check (`intake.py:471-473`), so when both fail `E-ITER-GH-READ` shows first (the text claims no order across steps 5 and 7); `create_run` also makes the folders `receipts`, `tmp`, `backup` and `guard` (step 8 names files only). `--resume` is not in `iterplan.py` (the text calls it a flag of the command layer, which no reader could check against the driver). Pin file: `/tmp/i2e/pins-cards-links-intake.md` (one old pin broken, nine new unpinned phrases).
