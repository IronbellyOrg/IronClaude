review: final, outside the 4-review cap

One blocking finding, in the rewritten rule for when a finding's text already contains the model's four yes/no answers (plan decision D8, line 41).

| # | Category | Location | What diverged | Evidence | Severity |
|---|---|---|---|---|---|
| H1 | Drift | `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part03Request-20261227-054337/TASK-WF-part03Request-20261227-054337.md:41` | Blocking (Decision): the repair narrowed the rule for spaced or quoted answers. It affects which findings are protected and which prompts the prompt builder refuses. | Baseline line 6 of `plan.diff`; `ftd/reply.py:33-35`, `:147-154` | HIGH |

**What breaks.** The old text covered four answers "in any form `reply._answered` accepts". That function (the part 02 check for "are there four readable answers here") first removes all spaces, quote marks, bold marks and code marks, including those between the answers.

The new text says "any form `reply._CHK` matches". That is the bare pattern, which allows no spaces or marks between the answers. The new text ignores them only "around the sign and the value".

So an implementer following the plan would not catch `chk=y, n, n, n` or `chk="y","n","n","n"` in a claim or proposed fix. Such a finding is not protected, the prompt builder does not refuse it, and the four answers reach the second prompt. That breaks "The built prompt holds no answer, tag or signal of any finding" (line 118). No listed test uses these forms (lines 102 and 117), so the wrong code would pass.

**Fix.**
- In line 41, say that all white space and quote, bold and code marks after `chk` are removed, including between the answers, before `reply._CHK` is matched. Letter case is ignored and either `=` or `:` counts.
- Add `chk=y, n, n, n` to the tests in lines 102 and 117.

**Does the wider rule now refuse honest findings?** No. A claim that triggers it is also protected, so it is never passed to the prompt builder. A claim quoting `chk=None` is still accepted. An odd string such as `chk: yyyy` would now be protected, which follows the plan's own "fails toward protection" constraint (line 30). I found no conflict with the other changed line or with the test list.

**Covered:** the two changed hunks (decision D8 and the matching test line in Task 3), their links to Task 4's prompt checks, Task 2's continuation-line rule, and the pattern and helper functions in `ftd/reply.py`. I did not reread the spec or review unchanged parts of the plan, and I ran no code.

verdict: FAIL

## Findings block

```findings-v1
{"id":"H1","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"or `chk` followed by `=` or `:` and four answers in any form `reply._CHK` matches","refs":["D8","Task 3","Task 4",".dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:33-35",".dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:152-154"],"claim":"Answers written with spaces or marks between them, such as chk=y, n, n, n, are neither protected nor refused, so they reach the disprove prompt."}
```
