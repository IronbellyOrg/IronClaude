9fa7d9300a990bf11231a08879c521b9c95d1413
family: git-error-unchecked
defect form: a captured git call whose return code is never read, so a git error reads as an empty answer
command: grep -nE "capture=True|\.returncode|\.stdout" scripts/release_prep_write.py
before:
98:    if subprocess.run(command).returncode:
126:    if not _git("status", "--porcelain=v1", "-z", "--", *paths, capture=True).stdout:
129:    if _git("add", "--", *paths).returncode:
134:    if _git("commit", "-m", rp.TITLE_PREFIX + version, "--", *paths).returncode:
143:        "status", "--porcelain=v1", "-z", "--untracked-files=all", capture=True
144:    ).stdout.split(b"\0")
165:    if _git("diff", "--quiet", "HEAD", "--", *_prep_paths(version)).returncode:
170:    if _git("add", "--", *paths).returncode:
174:    if _git("commit", "-m", rp.DOCS_TITLE_PREFIX + version, "--", *paths).returncode:
coupled sites: scripts/release_prep_write.py:126 (status in commit), :142-144 (status in _docs_paths), :165 (git diff --quiet in commit_docs, where exit 1 means changed and any other nonzero is an error), :170 (the add that takes the _docs_paths result)
after:
98:    if subprocess.run(command).returncode:
124:    if done.returncode not in ok:
126:        raise _GitError(f"git {args[0]} failed (exit {done.returncode}) {said}".strip())
138:    if not _git("status", "--porcelain=v1", "-z", "--", *paths).stdout:
155:    entries = listing.stdout.split(b"\0")
182:    ).returncode:
