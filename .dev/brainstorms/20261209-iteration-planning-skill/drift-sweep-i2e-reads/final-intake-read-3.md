sha256 of the file the reader was given: 0ce0aed1c3299d71297e80f50c7fe6dd79dc822ad9594fd012b6a5f93126b113
reader prompt: ./artifacts/reader-prompts/final-intake-read-3.md

(The "what held" list is shortened; disagreements, notes and not-verified lists are verbatim.)

Reader: one wrong statement, two omissions and two wording notes.

## Disagreements

**1. A (text states something wrong): repository name that holds "orca"**
- Text, in "Stops": "so a repository name, default branch, daily branch or trigger label that holds the letters `orca` stops intake with it" (that is, with `E-ITER-REPO-REFUSED`, exit 4).
- Code: `lib/intake.py:86-94` (`read_repositories`) wraps the first read of each repository, `g.api_json(f"repos/{r['repo']}")`, in `except ghmod.GhError`. It turns every `GhError` into `E-ITER-REPO-UNREADABLE`, exit 3.
- `lib/gh.py:292` has `read` call `validate` first, and `gh.py:122-127` raises `E-ITER-REPO-REFUSED` for "orca". That refusal is caught and re-labelled by the wrap.
- So a repository whose configured `owner/name` holds "orca" stops intake with `E-ITER-REPO-UNREADABLE`, exit 3. The text names the wrong code and exit for that case.
- The same applies to an organization name holding "orca", because the repository owner must equal the organization.
- The other three cases hold: a default branch (`intake.py:336-338`), a daily branch (`intake.py:374-376`) and a trigger label (`intake.py:509`) reach `validate` unwrapped, so they give `E-ITER-REPO-REFUSED`, exit 4.

**2. O (omission, reads as the whole rule): the scope of the "orca" stop**
- Text: the same sentence, which names the four things without saying where each is read.
- Code: the default branch is only used for an in-scope repository with a non-empty default branch (`intake.py:478-482`). The daily branch is only used for a watched repository (`intake.py:501-506`, then `373-376`). The trigger label is only read for a watched repository (`intake.py:507-511`).
- So a daily branch or trigger label holding "orca" on a repository that is not watched stops nothing. The same goes for a default branch on a repository that is out of scope. The text states no such limit.

**3. O (omission, reads as the whole rule): the approver's quoted words**
- Text, in "Waits and changes": `--source "<the approver's own words, in double quotes>"`.
- Code: `lib/rulings.py:29` sets `RE_QUOTE = ["“][^"”]{3,}["”]`. `rulings.py:253-254` refuses a `branch-role` ruling whose source lacks a quoted span of at least 3 characters between straight or curly double quotes. The refusal is `E-ITER-RULING-INVALID`, exit 4.
- The text omits the 3-character minimum. A source such as `"ok"` has only 2 characters inside the quotes and is refused.

## Notes (wording only)

- N1: order of steps. The text numbers "Check that `superclaude --version` runs…" as step 5 and the organization issue-field read as part of step 7. In `gather` the organization-field read and the release-name resolution (`intake.py:471-472`) both run before the review-engine check (`intake.py:473`). If both fail, the session sees the field-read stop first. No condition changes.
- N2: organization name in the "orca" list. The sentence does not name the organization. It also reaches `validate` through `orgs/<org>/issue-fields` and the GraphQL call. See item 1 for the repository-read path.

## What held (shortened)

Run opening (default team file, `--run` file-recording rule incl. no `facts.json`, `--session-model`, nothing written before the reads pass, run folder and files, `ends_0`); umask and permissions; steps 1 to 7 (every refusal, auth, repository order and exit codes, iteration, review engine, branch roles, approver rule order, watcher-ready conditions, 404 reads); result line; wait line and `ruling add` form; `--amend` behaviour and refused keys; sessions; `dir=` and an intake stop; Stops list and the orca/host triggers in `gh.py` (`://`, `--hostname`, `GH_HOST`, `{owner}`, `{repo}`, `:owner`, `:repo`, "orca" in any case, exit 4).

## Not verified

- `--resume <run-id>` and its `--config` refusal (command layer; the driver has no `--resume` flag).
- "The shipped example refused as it stands" (example file not read).
- The content of `templates/record.md` and that the stub "lists the unbuilt waves".
- "Gate G1: config, access and branch roles" (label found nowhere in the code read).
- `refs/return-contract.md` content. `keys.py` skimmed only.
