ffd9a7e91e2747345bd0a038b12f3845fa38e834
family: no-issue-form-narrowed
defect form: the no-issue pattern refuses every words part that starts with `issue-`, although only `issue-<digit>` belongs to the issue form.
command: grep -n -F -e '(?!issue-' -e 'belong to the issue form' -e '_NO_ISSUE_RE' -e 'no issue' tests/core/test_how_we_work_worktree_policy.py
before:
28:# Work with no issue: `<login>/<words>`. The login is required here, and words that
29:# start with `issue-` belong to the issue form above, never to this one.
30:_NO_ISSUE_RE = re.compile(
31:    r"^[A-Za-z0-9]+(-[A-Za-z0-9]+)*/(?!issue-)[a-z0-9]+(-[a-z0-9]+)*$"
52:        if _NO_ISSUE_RE.match(branch):
101:        "clayphi/fix-release-prep",  # 24; work with no issue: <login>/<words>
102:        "ironbelly/prep-notes",  # 20; no issue
103:        "clayphi/eval-race",  # 17; no issue
116:        "clayphi/issue-",  # no issue number
129:        "clayphi/fix_release",  # no issue: an underscore in the words
130:        "clayphi/Fix-prep",  # no issue: an upper-case letter in the words
131:        "clayphi/prep-6-4-2026",  # no issue: a 4 digit run in the words
132:        "clayphi/a-name-that-is-far-too-long",  # no issue: 35 characters
133:        "no-login-words",  # no issue: the login is required
after:
28:# Work with no issue: `<login>/<words>`. The login is required here, and words that
30:_NO_ISSUE_RE = re.compile(
31:    r"^[A-Za-z0-9]+(-[A-Za-z0-9]+)*/(?!issue-[0-9])[a-z0-9]+(-[a-z0-9]+)*$"
52:        if _NO_ISSUE_RE.match(branch):
101:        "clayphi/fix-release-prep",  # 24; work with no issue: <login>/<words>
102:        "ironbelly/prep-notes",  # 20; no issue
103:        "clayphi/eval-race",  # 17; no issue
104:        "clayphi/issue-tracker",  # 21; no issue: words may start with `issue-`
117:        "clayphi/issue-",  # no issue number
130:        "clayphi/fix_release",  # no issue: an underscore in the words
131:        "clayphi/Fix-prep",  # no issue: an upper-case letter in the words
132:        "clayphi/prep-6-4-2026",  # no issue: a 4 digit run in the words
133:        "clayphi/a-name-that-is-far-too-long",  # no issue: 35 characters
134:        "no-login-words",  # no issue: the login is required
coupled sites: lines 28-29 (the comment that states the rule), line 31 (the pattern), lines 101-103 (accepted no-issue cases: one case with words that start with `issue-` is added). Lines 116 and 129-133 keep their result and are not edited.
