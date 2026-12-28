1e69c83c1abd4532f86b71e466d8468cd3c93353
**Earlier blocking findings:** none, because this is the first review.

In the paths below, `R` stands for `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks`.

**Acceptance criteria**

- **T1.AC1: met** (bug file loading and swapping).
  - The three lists come back from the bug file (`T1.AC1@R/repro_first/check.py:59-75`).
  - A missing file or field is named in the error (`T1.AC1@R/repro_first/check.py:30-40`).
  - A refused bug is swapped only for a reserve bug of the same kind, so the 8 and 2 mix holds (`T1.AC1@R/repro_first/check.py:65-73`).
  - The pilot must be a reproducible bug (`T1.AC1@R/repro_first/check.py:41-42`).
  - Tests are at `T1.AC1@R/tests/test_repro_first.py:74-106`.
- **T1.AC2: met** (refused bugs are recorded).
  - Ids and reasons are written to `refused.json`, including when the reserve runs out (`T1.AC2@R/repro_first/check.py:55-56`, `:70`, `:74`).
  - Tests are at `T1.AC2@R/tests/test_repro_first.py:86` and `:169-173`.
- **T1.AC3: met** (cutting and refusing the bug report text).
  - The text is cut at the heading and pull request numbers are removed (`T1.AC3@R/repro_first/symptom.py:17-19`).
  - An empty body, a changed function name or a line number is refused (`T1.AC3@R/repro_first/symptom.py:20-24`).
  - `screen` returns the reason (`T1.AC3@R/repro_first/check.py:46-52`).
  - A title with an emptied body is tested (`T1.AC3@R/tests/test_repro_first.py:141-145`).
  - One narrow gap is noted below (F1.1).
- **T1.AC4: met** (the session folder).
  - The old code is used for a reproducible bug and the fixed code for a fixed one. `.dev/` is removed, and there is one forced-add commit with no remote (`T1.AC4@R/repro_first/session.py:50-62`).
  - I found no `.gitattributes` file that could drop files from the copy.
  - The test is at `T1.AC4@R/tests/test_repro_first.py:129-138`.

**Findings**

F1.1 ac=T1.AC3 at=R/repro_first/symptom.py:9 anchor="Text under a \"Fix approach\" or a cause heading" chk=n,n,n,n family=symptom-heading-forms fix=also treat a line underlined with `===` or `---` as a heading, and add one test covers="Text under a \"Fix approach\" or a cause heading and pull request numbers are removed": Medium, does not block. The cut only recognises headings that start with `#` and bold labels. A "Root cause" title underlined with `---`, or a list item such as `- **Root cause:** ...`, would stay in the text the session reads. I graded it as not blocking because the forms the criterion's examples and the tests use are handled. A search of the Markdown under `.dev/` showed only front-matter closers in the first 15 hits, not underlined headings. I did not read any real issue bodies.

No scope or safety breach found for this task. The test record shows 451 passed with exit code 0 (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/artifacts/t5-test-4.md:8`).

Not checked: I could not run anything and did not open the raw test log. I judged only Task 1, although later tasks edited the same files.
