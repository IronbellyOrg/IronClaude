271a4389513aaf1932ea1a60df6edce5617a51ad
Implementer claims (not evidence):
- Built expand_nested, stored_name, digest_of, url_credential, scan_nested_repos and _git_object_hit in scripts/worktree_cleanup.py; a nested git folder is listed file by file and stored as .git-embedded; symlinks are stored as links and never opened.
- scan_nested_repos refuses a nested repo that keeps objects elsewhere (gitfile, modules, worktrees, alternates), reads every object with cat-file --batch-all-objects --batch, checks the history path names, and scans every file under .git except objects/ with first_secret and url_credential.
- After review 1 the fix pass added _has_unread_object_file, which refuses any file under .git/objects that is not a loose object, a pack with its index or a few info files.
- Believed met: AC1 to AC10 through the new tests in test_archive.py and test_removal.py; AC11 by removing each rule in turn (done for the first implementation, not repeated after the fix pass).
