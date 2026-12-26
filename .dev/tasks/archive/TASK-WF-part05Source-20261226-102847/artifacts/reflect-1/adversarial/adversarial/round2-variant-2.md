| Status | Result |
|---|---|
| DONE | Answered the other side's criticisms, checked each of their repair texts against the plan, source and code, and settled both open disagreements. |
| NEXT | Apply the repair texts, using the corrected versions below where I did not accept theirs. |

Files cited:
- "plan": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- "source": `source.md` in the same folder
- "installer": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`

## Response to criticisms

1. **My card missed that the proof can read files left from the first run.** Conceded. Nothing in plan:42-46 clears them, and plan:49 can be satisfied by them.
2. **My card missed both problems with the "stored key was replaced" message.** Conceded. The 18 listed tests do not cover the message source:68 requires.
3. **My third finding (rows missing from the review's own coverage record) is not a plan defect.** Conceded.
4. **My fix for the old-function search was too loose.** Conceded. I accept the exact command.

Their new checks from round 2 hold, with one correction. Under their own new wording of plan:152, only two Tavily tests reach the new settings read, not three. The third (`tests/cli/test_install_mcp_tavily.py:321-344`) has a project-level entry. The grade does not change.

## Review of the final repair texts

**1. Old-function search, plan:166.** ACCEPT word for word. Test leftovers would still be caught, because replacing a missing function in a test raises an error.

**2. Delete the proof files before each run, between plan:44 and plan:45.** ACCEPT word for word.

**3. Replaced-key message, plan:152.** CORRECTED. Their text drops the source's sentence for an old project or local entry that holds a typed key, and source:68 requires it. A conditional form keeps the required words and is never false.

> - After a successful add of a keyed server the step also prints "keep `NAME` exported wherever Claude Code starts". Before removing an older entry that `claude mcp get` reports in the user's settings, it reads that entry with `read_user_mcp_entry` and keeps only one of three answers: typed key (its `env` holds a non-empty value for `NAME` other than the text `${NAME}`), no typed key (the entry was read and holds no such value), or unknown (another or unrecognised scope, or the entry was not found or could not be read). When an older entry was replaced and the add succeeded, it prints "the stored key was replaced by a reference to `NAME`" for a typed key, nothing about replacement for no typed key, and "if the older registration held a typed key, the stored key was replaced by a reference to `NAME`" for unknown. The old value is never printed or put into a command.

**4. New test after plan:142.** ACCEPT word for word. It fits the fix order: the read happens after the readiness check (plan:148) and before removal, and a late read fails because the fake has already deleted the entry. It matches the typed-key row at source:68 and still passes with my text in repair 3. It uses made-up values only.

**5. Dry-run assertion, plan:140.** ACCEPT word for word. Both cases now fail on today's code, and the planned message holds the asserted words.

**6. Failing-first criterion, plan:164.** CORRECTED. "Nine tests" is right: there are eight today (plan:135-142) plus one. The guard list names the right passes. But the plan never says the dry-run runs or the no-key case are separate test cases. If the executor writes each test as one function, they cannot "pass", and the criterion cannot be met.

> - With `proof: succeeded`: `./artifacts/t5-failing.md` is the summary of one run of the nine tests above on the code before the fix. The only passes it shows are guards: `test_up_to_date_keyed_server_is_left_alone` and, where they are separate cases, the dry-run cases of `test_key_from_the_environment_never_reaches_a_command` and the no-key case of `test_replaced_typed_key_is_reported`. Every other case fails.

**7. Disclosure in the pull request text, plan:31.** CORRECTED. Project-level registration is not proven either.

> and say what was not checked, including, with `proof: succeeded`, that the reference was proven only for a server in the user's settings, not for `--scope local` or `--scope project`

**8. Folder-wide test run, after plan:182.** ACCEPT word for word. The command already goes to the coordinator (plan:28), so this adds no new run.

**9. Record the stored gateway-type entry, after plan:46.** ACCEPT the bullet word for word. Running `claude mcp add` twice stays within plan:23: the coordinator is asked before Task 1 starts the real program, so these commands are part of that question and should be named in it. They use the scratch profile, install nothing and need no key. Their results need an owner in the criteria, so also append to plan:52:

> With `succeeded` or `failed` it also holds the stored `proof-sse` entry and the second add's exit code and error text.

**10. "Depends on: Task 1" for Task 2, and the addition to plan:72.** CORRECTED: do not add the dependency line.
- Task 1 already comes first in the plan.
- The line sits badly under the heading "Honest results that need no proof" (plan:56).
- If Task 1 ended unfinished, the line could hold Task 2 back, against source:56: "The rest of this work still ships."
- I found no rule in the implement skill that says how such a line is enforced.

Their sentence "If Task 1 did not run" is also off, because Task 1 always writes a record. Append to plan:72 instead:

> When `./artifacts/t1-proof.md` holds a stored entry with other keys or another "already exists" text, the comparison and the test entries use the recorded ones. When it holds no stored entry, the task's notes and the pull request say that the stored form of the entry was not checked. This task ships whatever the record's first line says.

**11. Temporary home for the Tavily tests, after plan:161.** ACCEPT word for word. All outside programs in that file are faked, and a missing settings folder reads as empty.

**12. Wording notes, plan:15, plan:103 and plan:205.** ACCEPT.

No repair puts a real key anywhere or adds a command that runs on the shared machine without the coordinator being asked.

## Remaining disagreements settled

- **Temporary home for the Tavily tests: I now agree, Medium with their one fixture.** Source:162 requires a temporary home in every test, and the key change makes some of these tests read the settings file. Nothing is changed or printed, so it does not block.
- **Unproven local setting: I now agree with one disclosure sentence, with project added (repair 7).** Source:54 chose the user's settings for the proof on purpose. A third stand-in server adds a new decision branch the source did not ask for. The remaining risk: a local or project server could get no working key while the installer reports success.

## Final per-point positions

| Point | Final grade | Agree with other side | Reason |
|---|---|---|---|
| Card layout (S-001) | Not a plan finding | Yes | About the cards only. |
| Search check against the required test (C-001) | Blocking (Decision) | Yes | Plan:137 and plan:166 cannot both hold. |
| Proof can read leftover files (C-002) | Blocking (Decision) | Yes | The result decides whether the key change is built. |
| Replaced-key message has no test or read order (C-003) | Medium | Yes | The behaviour is in the plan; the check and order are not. |
| Message can be false (C-004) | Medium | Yes on grade, not on wording | See repair 3. |
| Local setting not proven (C-005) | Medium | Yes | Disclose it, including project. |
| Folder-wide run has no owner (C-006) | Medium | Yes | Source:128 requires it and no task records it. |
| Coverage record rows (C-007) | Not a plan finding | Yes | The plan delivers both obligations. |
| Dry-run cases and failure count (C-008) | Medium | Yes | Criterion wording corrected in repair 6. |
| Stored gateway entry unverified (C-009) | Medium | Yes | A wrong guess fails loudly and loses nothing. |
| Number of blocking findings (X-001) | Two | Yes | Both FAIL verdicts stand. |
| Key findings depend on the proof succeeding (A-001) | Not a separate finding | Yes | Fix the plan now. |
| Gateway entry assumption (A-002) | Covered by C-009 | Yes | A guess, not a fact. |
| Temporary home for Tavily tests | Medium | Yes | See above. |

## Still open

- No grade is in dispute.
- The other side has not seen my corrections to repairs 3, 6, 7, 9 and 10.
- **One new item, outside the debated points (Medium).** Task 6 removes the only use of `pytest` in `tests/cli/test_install_mcp_tavily.py` (line 371), but plan:177 only mentions removing `os`. If the new fixture from repair 11 is not built, `import pytest` is left unused and the lint check would flag it. Fix: have plan:177 remove `os` and `pytest` when nothing else uses them.

I ran no tests or commands and did not check how the real Claude Code program stores, expands or starts servers.
