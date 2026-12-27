# The secret scan of `/sc:auggie-review`: results, coverage and the commit hook

## In plain words

Background: `/sc:auggie-review` can now scan the files it reviews for secrets, offline, with an optional library. This page records what was measured, what the review is and is not known to catch, and the open choice about the commit hook.
What each answer does: Keep: the commit hook stays as it is. Replace: a new scanner blocks commits and the old allow list is no longer read. Both: two scanners run and both must pass.
Risks: the scan misses some secrets, and reviewing only masked copies rests on instructions.

## Measured results of the library (observed)

Library `kingfisher-secret-scanner` 1.7.5, default rules, fake secrets made at run time, 2026-12-27. Source: the `measure()` run of `tests/commands/test_auggie_review_secret_scan.py`.

| Case | Expected | Hits | Missed | Mistaken |
|---|---|---|---|---|
| two secrets on one line | 2 | 2 | 0 | 0 |
| key over several lines | 1 | 1 | 0 | 0 |
| after non-ASCII text | 1 | 1 | 0 | 0 |
| Windows line endings | 1 | 1 | 0 | 0 |
| harmless text | 0 | 0 | 0 | 0 |

A traced scan opened no internet connection and started no other program (same test file).

Misses seen by hand, not asserted by a test: a private-key block with a random body, and a well formed 1024-bit key, were not reported.

## What the review is known to catch

"Observed" means a run showed it. "Untested" means only the instructions say so.

| Kind of fault | State | Source |
|---|---|---|
| A hardcoded secret, found by the scan | Observed: a snapshot run on a planted fake token reported it on the right line | live snapshot run of issue 1854, 2026-12-27, followed by hand from the project copies, not through the slash command |
| A hardcoded secret, found by the model | Observed for the lead reviewer only; untested for the blind second reviewer | text of pull request 1872, "Security checks the old program covered" |
| Database (SQL) injection | Untested: no reviewer was shown a real fault | same section of pull request 1872 |
| Browser injection (cross-site scripting) | Untested: no positive case | same section of pull request 1872 |
| Layering violations | Untested: no positive case, and code search sees only pushed code of the base branch | same section of pull request 1872 |

Observed: the four later live runs reported in the comment of 2026-12-26 15:32 UTC on issue 1793 exercised the target modes and worker mode; both pull request runs ended partial. Untested by those runs: injection, layering and the blind second reviewer (all four were standard depth).

Recommendation: before choosing any tool for injection or layering, run the review on small planted faults of each kind and record what it finds. No tool is chosen here.

## The commit hook: three choices

Today `.pre-commit-config.yaml` runs `detect-secrets` 1.4.0 against `.secrets.baseline` (47 entries in 34 files on 2026-12-27). No hook file is changed by issue 1854.

| Choice | What it does | Effect on the `.secrets.baseline` entries |
|---|---|---|
| Keep `detect-secrets` | Commits are checked as today | All entries keep working |
| Replace it with a Kingfisher hook | Kingfisher ships pre-commit hooks; `--no-validate` is needed to stay offline | The entries are no longer read. Kingfisher documents its own baseline file format, so known findings need a new baseline |
| Run both | A commit must pass both scanners | All entries keep working for `detect-secrets`; Kingfisher needs its own baseline as well |

The Kingfisher facts come from its documentation (`docs/BASELINE.md`, `docs/INSTALLATION.md` and `.pre-commit-hooks.yaml` of `mongodb/kingfisher`), not from a run. Its hook needs the Kingfisher program or downloads it, which this project's scan does not use.

Recommendation (agent): keep `detect-secrets`. It works, its allow list is in place, and nothing measured here compares the two on this repository.

Choice: keep `detect-secrets`. Decided by the `/sc:decide` command and relayed by the coordinator on 2026-12-27. This is not an owner ruling, and the owner can change it.

Sent to the owner through the coordinator: sent to the coordinator 2026-12-27 09:57 UTC as a message to pass on (queued, message msg_00f135ae36a0). The coordinator answered the same day with the choice above.

## Known limits

- Without the library the input copies are saved as before, unmasked.
- That the reviewers read only the masked copies rests on instructions, not on tool permissions. The second reviewer's own instructions still mention the working folder.
- Results of code search and `codegraph_search` are not masked.
- A value the scanner misses is not masked.
- A hit in a file that the name search only displays is listed as a finding, although that file was not reviewed.
- A snapshot of a file under `.dev/` searches all of `.dev/` and can end incomplete.
- The jobs in `.github/workflows/test.yml` install only the `dev` extra, so the tests that use the real library are skipped there.
- The custom secret hook in `.pre-commit-config.yaml` runs on YAML files only.
