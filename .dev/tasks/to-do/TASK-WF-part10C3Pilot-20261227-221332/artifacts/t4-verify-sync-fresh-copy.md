## In plain words

Background: the sync check fails in this worktree on two extra local files (`finding-profile.md` of the cleanup-audit skill, `entry.md` of the coordinator skill, both in the local installed copies). The guard refused the worker's fresh-copy run, so the coordinator ran it.
What each answer does: No answer needed.
Risks: the result below is the coordinator's report; the worker did not observe the run. The worktree's own `make verify-sync` still exits 2 (`t4-verify-sync.md`).

Coordinator decision of 2026-12-27, quoted: "finish without removing the files. Record the local sync failure with the two file names, and also run make verify-sync on a fresh copy of the tracked sources (as part 11 of issue 1775 did) and save that result; hosted checks must pass."

Coordinator message of 2026-12-27, quoted: "I ran the fresh-copy check (git archive of your HEAD 46f1bf5b78 into an empty folder, make sync-dev then make verify-sync): both exit 0, all components in sync; your branch changes nothing under src."
