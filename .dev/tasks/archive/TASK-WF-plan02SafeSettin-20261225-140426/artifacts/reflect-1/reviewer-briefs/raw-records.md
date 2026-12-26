# Generated records kept out of git

Owner rule of 2026-12-23: generated logs and evidence files over 1000 lines stay out of git.

| File | Lines | sha256 | Where it is |
|---|---|---|---|
| `reviewer-1.md` | 1158 | `d7426e6117ce0ce6f2ae3bf1b58202e6a3022712a500917ccd4b68cc46934c5f` | this folder, in the `issue-1766` worktree (on disk, not tracked) |

It is the brief given to reviewer 1 (persona: analyzer) of the first plan review of sub-issue 1800 of issue 1766. It was tracked in commit `6d7a5e01b` and taken out of the tracked set by a later commit on the same branch, so that commit still holds its text.

Archive the worktree and check the archive before removing it. A plain `git add .dev/tasks` in that worktree would track the file again: leave it out.
