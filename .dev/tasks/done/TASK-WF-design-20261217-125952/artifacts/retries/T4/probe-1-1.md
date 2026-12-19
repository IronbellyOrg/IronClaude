fcc80bf31bd95b134be612cd82a92e2b7f6c6019
family=docstring-git-verbs
defect form: the docstring lists the git commands drift runs and the list is shorter than what cmd_drift calls
search: grep -n -F -e 'only reads' -e 'git show' -e rev-parse -e merge-base src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
before:
35:Writes: `tag`, `baseline` and `drift` write nothing (`drift` only reads with `git show`, `log`,
36:`diff` and `merge-base`). `lineage` writes only remote-tracking refs and, when
97:    code, out, _ = git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
268:            "merge-base", "--is-ancestor", tag_commit, f"refs/remotes/origin/{branch}"
320:    """The version the package metadata holds at `commit` (read with `git show`), or None."""
371:            "merge-base", "--is-ancestor", f"refs/remotes/origin/{branch}", commit
433:    code, out, _ = git("rev-parse", "--show-toplevel")
964:    if git("merge-base", "--is-ancestor", anchor, head)[0] != 0:
coupled sites: the Writes paragraph of the module docstring and the drift entry above it; the git calls of cmd_drift, _name_status, _repo_root and _local_commit
after:
35:Writes: `tag`, `baseline` and `drift` write nothing (`drift` only reads, with `git rev-parse`,
36:`show`, `log`, `diff` and `merge-base`). `lineage` writes only remote-tracking refs and, when
97:    code, out, _ = git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
268:            "merge-base", "--is-ancestor", tag_commit, f"refs/remotes/origin/{branch}"
320:    """The version the package metadata holds at `commit` (read with `git show`), or None."""
371:            "merge-base", "--is-ancestor", f"refs/remotes/origin/{branch}", commit
433:    code, out, _ = git("rev-parse", "--show-toplevel")
964:    if git("merge-base", "--is-ancestor", anchor, head)[0] != 0:
