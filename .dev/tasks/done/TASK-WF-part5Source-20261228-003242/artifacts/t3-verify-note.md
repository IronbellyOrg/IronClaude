# Why there are two sync-check records

`t3-verify.md` (exit 2) ran in this worktree. Its one failure is a file left in the ignored local copy folder after the integration branch removed that script (commit 08fe2383e2, "remove the unregistered file-changed hook and its readers"): sync-dev copies files but does not delete them. The session's launch guard forbids touching that folder, so the leftover was not removed.

`t3-verify-clean.md` (exit 0) ran `make sync-dev` and `make verify-sync` on a scratch copy of the tracked files, which has no leftover. The hosted checks run on a fresh checkout.
