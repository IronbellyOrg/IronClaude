T26 notes (review-1 PASS, no blocking finding)
- Medium 1 (follow-up candidate, not edited): promote.sh lines 538 and 541 (`{ rmdir "$WT"; refuse gh_failed "git worktree add ... failed" }`) are classified read-only with a reason that says the line runs nothing; each line runs rmdir on the script's own empty temporary folder. Not a git or gh write, so the category is safe; the reason text is wrong. Fix: classify never-worker, or reword the reason.
- Note 1: gh issue create, gh issue comment, git branch -D, rmdir and rm are outside WRITE_VERB_RE, so no rows exist for them; the matcher was not loosened (task rule). The never-as-worker listing covers them.
- Note 2: architecture doc line ~740 still has the old 6-name list inside a dated snapshot section; left as history.
- Slip by the implementer: it ran `rm -r /tmp/rt26-dir.txt`, a file it made outside its own mktemp directory. Nothing else was touched.
