review: 3 of 4

Paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-part04Source-20261227-065955/`. "Source" is `source.md` there, and "plan" is the `TASK-WF-...065955.md` file.

**Earlier blockers**
- **F15 (putting quotes on `auth` gets past the second check): open.** The published source still has the old rule.
- **F16 (quoting or escaping `gh` gets past it): open.** Same cause.
- **F17 (braces right after `gh` get past it): open.** Same cause.

**Findings**

**F21, Blocking (Safety): the repaired source was never published into the package.**
- The plan says to change the script "exactly as the source section 'The rule' says" (plan:30). It also names "the source's cleaned copy of `cmd`" and "the source's `${s//...}` exception" (plan:33, 35).
- Source lines 25-40 have neither. They hold the old pattern on the raw command, and the refused test list (source:49) has none of the 8 new commands.
- Following the plan builds the old rule. Its tests pass, and `gh <<<search "auth" token` still prints the GitHub login token.
- The revision log says the source was changed. The changed copy is at `/tmp/sc-workflow-revise.4dofcd2e/TASK-WF-part04Source-20261227-065955/source.md`. I read it, and it has the cleaned-copy rule and the 8 commands.
- **Fix:** copy that file over the package source, then add back the "Revision 1" section (current source:73-77). Do it soon, because `/tmp` may be cleared.

**F22, Blocking (Safety): the repaired rule in that `/tmp` copy still lets one form through.**
- `gh <<<search {auth,token}` and `gh {search}>/dev/null {auth,token}` pass.
- The guard reads the group word as `search`. The new pattern needs a space, `<` or `>` before `auth`, and here there is a `{`. Bash expands the braces and runs `gh auth token`.
- None of the listed known limits covers braces.
- **Fix:** in the second pattern, change `[[:space:]<>]auth` to `[[:space:]<>{},]auth`. Add both commands to the refused list. Add a known limit: a subcommand word pieced together by braces or a variable after a redirection is not seen.

**F23, Note: one known limit is worded too narrowly.** The repaired source says a subcommand written with `$'..'` escape codes is missed "behind a wrapper". `gh <<<search $'\x61uth' token` is also missed with no wrapper. **Fix:** say "behind a wrapper or after a redirection".

**The rest of the repaired rule (the `/tmp` copy)**
- **Other bypasses:** apart from F22 and the F23 spelling, I found none that the source claims to refuse.
- **Allowed commands:** all the listed ones stay allowed.
- **Existing tests:** I found none it would break, including the table of expected `gh` verdicts (`test_gh_grid_oracle`) and the two `curl ... $(gh auth token)` cases.

**Not checked:** I ran nothing, so the shell behaviour comes from reading the code. The two new text replacements have not been timed. I did not try `SendMessage`, because both earlier helpers reported that the launch guard refuses it in this session, so this reply is the report.

**FAIL**

## Findings block

```findings-v1
{"prior":"F15","status":"open"}
{"prior":"F16","status":"open"}
{"prior":"F17","status":"open"}
{"id":"F21","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"on the source's cleaned copy of `cmd`; F15, F16, F17","refs":["source.md:25-40","source.md:49","artifacts/revision-log.md"],"claim":"The package source.md still holds the old second check and old test list, so following the plan leaves the quoted, escaped and brace bypasses of gh auth open.","repeat_of":"2:F15"}
{"id":"F22","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"the forms that could hide an option or the group word are refused, apart from the source's known limits (F15).","refs":["/tmp/sc-workflow-revise.4dofcd2e/TASK-WF-part04Source-20261227-065955/source.md:36"],"claim":"Even the repaired pattern lets `gh <<<search {auth,token}` through, which bash runs as gh auth token and which no known limit lists."}
{"id":"F23","severity":"MINOR","blocking":false,"category":"other","anchor":"every known limit of the source; the rule that an open security finding is reported to the coordinator","refs":["/tmp/sc-workflow-revise.4dofcd2e/TASK-WF-part04Source-20261227-065955/source.md:40"],"claim":"The ANSI-C escape-code limit says 'behind a wrapper', but the spelling is also missed after a redirection with no wrapper."}
```
