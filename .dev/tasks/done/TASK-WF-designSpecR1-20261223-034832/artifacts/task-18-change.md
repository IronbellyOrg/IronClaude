# Coordinator-approved change to Task 18 (2026-12-23, question q-96cf3f)

First answer, quoted: "convert all three. The owner's rule of 2026-12-23 covers them: 'no files longer than 1000 lines kept out but only log files ir evidence, not code or planning docs. just generated artifacts', and saved change files are generated. Each summary names the file it replaces, its line count and sha256, the base and head commit or tree ids with the exact git command that makes the same change again, and the list of files changed with their line counts. The two retry notes keep their text and get one line pointing to the summary. Record it as a coordinator-approved change to Task 18, so the run does not end as partial for this reason."

Correction and additions, quoted: "(1) These are diffs of failed attempts, so there may be no commit to make them again from. Name a git command only if it works from a commit that stays; otherwise say that the full copy is the only one and give its path. (2) Check that each full copy in the ignored log folder equals the original (sha256, or the same line numbers if a secret was removed) before you replace the original, because the retry notes cite line numbers; the added line in each note says the line numbers refer to the full copy. (3) Do it as a one-off step and leave the tool's rule against moving cited files as it is, with no exemption in the size check. (4) The full versions are already staged: make sure the summaries replace them in the index before the commit, and that the size check passes on the commit too. (5) Write in result.md that this worktree must be archived and verified before it is removed."

What Task 18 does for `./artifacts/retries/T5/attempt-2.diff`, `attempt-3.diff` and `attempt-4.diff`, once, by hand:

- Put a full copy of each in the ignored log folder and check it equals the original before the original is replaced.
- Replace each with a summary: the replaced file's name, line count and sha256; the path of the full copy, stated as the only copy; the changed files with their line counts. No git command is named: the saved trees of these failed attempts belong to no commit that stays.
- Add one line to each retry note that cites a replaced file, saying its line numbers refer to the full copy. The notes keep their text.
- Change no rule of the `evidence` command and add no exemption to the size check.
- Make the summaries replace the full files in the index, and run the size check on the commit too.
- Write in `.dev/issues/1591/result.md` that this worktree must be archived and verified before it is removed.

A cited refusal for these three files is not listed as open and does not make the run `partial`.
