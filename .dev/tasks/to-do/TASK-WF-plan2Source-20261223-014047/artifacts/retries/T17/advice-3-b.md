model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T17.AC1 | The last review marks it met (`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T17/review-2.md:2`). The open defects are in the extraction that feeds the claim rows. The list tail accepts any number after a comma, "and" or "or", whatever the head word is and whatever follows the number (`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T17/attempt-2.diff:90`). The splitter then cuts at every number, so it also cuts ranges (`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T17/attempt-2.diff:122`). The list test has no date, count or range (`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T17/attempt-2.diff:649`). | Change only the list constants, the `line` and `issue` patterns and `_each`, and add one parametrized test. Leave coverage, repair and BLOCKED logic as they are. |
| T17.AC2 | The last review marks it met (`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T17/review-2.md:3`). | None. Restore the attempt 2 brief, `verifier_brief` and their test unchanged. |
| T17.AC3 | The last review marks it met (`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T17/review-2.md:4`). | None. Restore `require_fresh_context` and its tests unchanged. |

differs-by: the head word decides whether a list exists. Only a plural head ("issues", "pull requests", "PRs", "lines") may take further bare numbers, and the list is split at the same separators that matched it, never at each number.

steps:
1. Restore these five files with `git show e8d6b8f89c7dbe1213ac90a25cd69fa8063825fa:<path>`, then confirm they match `attempt-2.diff`. I could not run git, so I have not checked that this commit holds attempt 2.
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/spec/decide-spec.md`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/claims.py`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/skills/sc-decide-protocol/refs/stages.md`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_claims.py`

2. In `claims.py`, replace the `MORE` comment and constant with the block below. The guard rejects dates, decimals, percentages, "407 of 407" and counted things. It applies to further numbers and range ends, never to the first number.
   ```python
   # Only a plural head starts a list: "issues 915 and 916", "lines 91 to 93, 99 and 100".
   # shortcut: a count with an adjective ("issues 915, 916 and 3 new tests") still reads as a
   # listed number, extend NOT_A_COUNT when a card shows one
   NOT_A_COUNT = (
       r"\b(?![-.,:/]\d|%| (?:out )?of \d| (?:tests|files|cards|cases|commits|comments"
       r"|issues|lines|PRs|agents|people|days|hours|others|more)\b)"
   )
   ITEM = rf"\d+\b(?:(?:-| to )\d+{NOT_A_COUNT})?"
   SEPARATOR = r"(?:, (?:and |or )?| and | or )"
   MORE = rf"(?:{SEPARATOR}#?{ITEM}{NOT_A_COUNT})*"
   ```

3. Replace the two entries in `TYPED`. A singular head takes no list, which closes both F2.1 examples. "#12 and #13" still gives two claims, because each `#` number matches on its own.
   ```python
   "line": rf"\b(?i:lines) {ITEM}{MORE}|\b(?i:line) {ITEM}",
   "issue": rf"\b(?i:issues|pull requests|PRs) #?{ITEM}{MORE}"
   r"|(?:#|\b(?i:issue|pull request|PR) #?)\d+\b",
   ```

4. Replace `_each` so that it splits only at `SEPARATOR`. This closes F2.2, because "a to b" and "a-b" contain no separator.
   ```python
   def _each(kind: str, text: str) -> list[str]:
       """One claim for each item of a listed line or issue reference; a range is one item."""
       if kind not in ("line", "issue"):
           return [text]
       first, *more = re.split(SEPARATOR, text)
       head = re.match(r"\D*", first)[0]
       return [first, *(head + item.lstrip("#") for item in more)]
   ```

5. Keep the existing list and quotation test. Add one parametrized test in `test_claims.py` that calls `claims.extract_card(card("d1", constraints=[said]))` and compares the exact list of `text` values whose `kind` is `line` or `issue`. Exact equality catches both invented and lost claims. Cases:
   - "It merged in issue 1623, 2026-12-23." gives `["issue 1623"]`
   - "Issues 1622 and 1623, 2026-12-23." gives `["Issues 1622", "Issues 1623"]`
   - "Issue 409 and 3 tests cover it." gives `["Issue 409"]`
   - "Line 40 and 120 tests agree." gives `["Line 40"]`
   - "Issues 915 and 916 and 3 tests cover it." gives `["Issues 915", "Issues 916"]`
   - "Issues 915 and 916, 407 of 407 passed." gives `["Issues 915", "Issues 916"]`
   - "The fix for issues 915 and 916 needs a test." gives `["issues 915", "issues 916"]`
   - "Issues #12 and #13 are closed." gives `["Issues #12", "Issues #13"]`
   - "See lines 91 to 93." gives `["lines 91 to 93"]`
   - "See lines 91-93, 99 and 101 to 103." gives `["lines 91-93", "lines 99", "lines 101 to 103"]`

6. Run the new test against the restored attempt 2 code first and confirm that the date, count and range cases fail. Then apply steps 2 to 4 and run both commands recorded in `/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T17/extras-2.log:1` and `:3`.

7. Change nothing else, and report these limits in the attempt's approach file. I traced the patterns by hand and did not run them. A bare number after a singular head ("issue 915 and 916") is deliberately not extracted, and the verifier brief already asks for an added row for a statement that no row covers. A count with an adjective after a plural head can still be misread, as the code comment says.
