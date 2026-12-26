284a2e23be5f049bc18e3f2399cf94408ece9302
family: reply-value-raises
defect form: a value of the reply reaches a git call that can exit with an error, and the error is not caught
command: grep -n -e 'notes._git(' -- .dev/eval-workspaces/exp-finding-followups/answer.py
before:
32:        return notes._git(repo, "show", f"{commit}:{path}")
80:    log = notes._git(repo, "log", f"--max-count={MAX_COMMITS}", "--format=%H%x09%s", f"{landing}..{pool}", "--", path)
89:    parents = notes._git(repo, "rev-list", "--parents", "-n", "1", commit).split()[1:]
91:        diff = notes._git(
116:    subject = notes._git(repo, "show", "-s", "--format=%s", landing).rstrip("\n")
coupled sites: line 32 (_file) is the site of the finding: `quote_path` of the reply gets there once it is a name of the tree, and the tree also lists a link to another repository, which `git show` cannot print (or, when this repository holds the linked commit, prints as that commit's text, which is not file text). Lines 89 and 91 (changed_lines) get the `commit` of the reply only after check_fixed found it among the commits of the packet (answer.py, "the named commit goes to git only after"). Lines 80 and 116 get values of the finding row only, never of the reply. code_window, landing_text and check_fixed call _file with the cited path of the finding, so the same repair covers a finding that cites such a link.
after:
33:        return notes._git(repo, "cat-file", "blob", f"{commit}:{path}")
81:    log = notes._git(repo, "log", f"--max-count={MAX_COMMITS}", "--format=%H%x09%s", f"{landing}..{pool}", "--", path)
90:    parents = notes._git(repo, "rev-list", "--parents", "-n", "1", commit).split()[1:]
92:        diff = notes._git(
117:    subject = notes._git(repo, "show", "-s", "--format=%s", landing).rstrip("\n")
after note: line 33 now asks git for a file object only (`cat-file blob`), which fails for a link whether or not the linked commit is here, and _file returns None for that failure (answer.py:32-35). Finding F1.2 of the same review (a wrong reason word of `refuted` was labelled `failed:quote`) was repaired in the same pass: the label is now `failed:no reason word`.
