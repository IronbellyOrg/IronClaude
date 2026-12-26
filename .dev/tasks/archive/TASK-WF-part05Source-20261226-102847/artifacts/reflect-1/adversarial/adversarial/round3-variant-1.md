| Status | Result |
|---|---|
| DONE | Checked all nine open items against the plan, the source, the installer and the tests. One is blocking: the proof could pass even if the real key ends up stored. |
| NEXT | The team lead merges the repairs below with the ones already agreed. |

Short names used below:
- "plan": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- "source": `source.md` in the same folder
- "installer": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`

## Round 3 positions

### INV-001: ACCEPT, Blocking (Decision)
**Reason:** A Claude Code that fills in the variable while adding the server, and also fills in references at start, would still end "proof: succeeded". The proof adds the servers before it exports the variable (plan:43, then plan:45), while the installer adds with it set (plan:148, plan:151). The plan notes and records the stored text (plan:44, plan:52), but the success rule ignores it (plan:49), against source:60 ("registers the text `NAME=${NAME}`, never the value"). My card missed this.

**Goes into:** a new finding about the proof's success rule.

**Repair:** at plan:43, replace "Register it twice in the user's settings with the real program:" with:
> With `SC_PROOF_VALUE=made-up-proof-value` exported (the installer also adds with the variable set), register it twice in the user's settings with the real program, passing `${SC_PROOF_VALUE}` in single quotes so that the shell does not fill it in:

Replace plan:49 with:
> The proof succeeded only when the stored value of `proof-a` in `config/.claude.json`, read right after that add, is exactly the text `${SC_PROOF_VALUE}`, `proof-a` wrote `made-up-proof-value` in the run with the variable set and `proof-b` was started in the run with the variable unset.

The single quotes matter: once the variable is exported first, an unquoted form would store the value and fail the proof wrongly.

### INV-002: QUALIFY, Medium
**Reason:** The claim is right: the agreed fallback sentence ("if the older registration held a typed key, the stored key was replaced by a reference to `NAME`") contains the words the new test looks for. The plan's required behaviour is still correct and only the test is too loose, so it ranks with the other gaps in that test (source:68, agreed repairs 3 and 4).

**Goes into:** the repair of the replaced-key message (C-003/C-004).

**Repair:** in the new test added after plan:142, replace "and not `made-up-old-value`" with:
> and holds neither "if the older registration held" nor `made-up-old-value`

### INV-003: ACCEPT, Medium
**Reason:** Neither test case reaches the "unknown" answer. The existing project-scope test (`/home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_mcp_tavily.py:321-344`) checks only which scope is removed, not the message.

**Goes into:** the repair of the replaced-key message (C-003/C-004).

**Repair:** append to the same new test:
> A third case, where `claude mcp get` reports the older command with `Scope: Project config` and `.claude.json` holds no user entry: the result is `True` and the output holds "if the older registration held a typed key".

The test count stays nine, and this case fails on today's code like the typed-key case.

### INV-004: QUALIFY, Medium
**Reason:** The installer looks for "already exists" only in the error output (installer:470). "Error text" in the agreed proof step already means that, but a returned log can merge the two output streams, so the record should say which one carried the text.

**Goes into:** the repair of the stored gateway entry (C-009).

**Repair:** in the agreed bullet after plan:46, replace "and the second call's exit code and error text." with:
> and the second call's exit code, its error text, and whether that text came on standard output or standard error (save the two to separate files in the scratch folder).

Append to the agreed addition at plan:72:
> If the record shows the "already exists" text on standard output, the code reads that stream and the test fake answers on it.

### INV-005: ACCEPT, Medium
**Reason:** The agreed addition to plan:52 demands a stored entry, while the agreed addition to plan:72 allows there to be none. If the add is refused, the plan:52 check cannot be met.

**Goes into:** the repair of the stored gateway entry (C-009).

**Repair:** replace the agreed addition to plan:52 with:
> With `succeeded` or `failed` it also holds the stored `proof-sse` entry, or says that none was stored and why, and the second add's exit code and error text when it ran.

### INV-006: ACCEPT, Medium
**Reason:** Plan:148 and source:60 both say "set and not empty", but no test sets an empty value (plan:135-142). A build that only checks that the name exists would pass and could replace a working entry with a reference to nothing. The plan states the right behaviour, so this is a missing test case.

**Goes into:** a small new finding.

**Repair:** at plan:136, replace "the variable is not set and `claude mcp get` shows an older command." with:
> the variable is not set (first case) or set to an empty string (second case), and `claude mcp get` shows an older command.

Both cases fail on today's code, so the failing-first rule at plan:164 still holds.

### INV-007: QUALIFY, Medium, separate follow-up (outside this source)
**Reason:** The fact is right: the "old to new" line prints the old command and arguments (installer:1184-1187, built at :596-621), and for HTTP servers the header values too (:1160-1171), which the fault-finder missed. The installer's own key goes in an environment setting (:1238), which that line never reads, and I found no key-in-URL registration form in the repository outside `.dev`. The source covers keys the installer puts into commands (source:25-26, source:60-81) and says nothing about printing a hand-made entry. The "no key in any log line" rule (source:200, plan:24) is about how this work is carried out.

**Goes into:** a follow-up note, with no behaviour change. The fault-finder's fix would clash with "the existing preview lines are kept" (plan:150) and would miss the HTTP headers.

**Repair:** append to plan:32:
> Also not part of this work, and a follow-up: the re-register line prints an older entry's command, arguments and, for an HTTP server, header values, so a key typed there by hand reaches the output, as it does today. The pull request text says so.

### INV-008: QUALIFY, Medium
**Reason:** The pull request list omits the folder-wide test record (plan:31). "Stays unproven without anyone seeing it" is overstated, because plan:31 already requires "say what was not checked" and source:128 is a named acceptance check.

**Goes into:** the repair of the folder-wide run (C-006).

**Repair:** at plan:31, after "the passing run `./artifacts/t6-passing.md`," insert:
> the folder-wide run `./artifacts/t6-acceptance.md` (saying "not run" when no log arrived),

### INV-009: QUALIFY, Medium
**Reason:** Both edge cases are real: the entry check stops at "is it an object" (installer:757), and the caller does not catch the error a non-object `env` would raise (:1442), although that happens before any removal. The proposed rule "anything starting with `${` is not a typed key" is wrong for `${NAME:-made-up-old-value}`, which holds a typed key as its default, so such values should count as unknown.

**Goes into:** the repair of the replaced-key message (C-004).

**Repair:** in the agreed replacement for plan:152, replace the bracketed definitions of the three answers with:
> typed key (its `env` holds for `NAME` a non-empty text that does not start with `${`), no typed key (the entry was read and `NAME` is absent, empty or exactly `${NAME}`), or unknown (another or unrecognised scope, the entry was not found or could not be read, its `env` is not an object, or the value starts with `${` and is not exactly `${NAME}`)

## Items where I expect disagreement
- **Loose test wording (INV-002):** the fault-finder rates it HIGH. I rate it Medium, the same as the earlier finding that there was no test at all.
- **Printing an old hand-typed key (INV-007):** the other side may call it blocking because a secret can reach the screen. I say following the plan exposes nothing that today's code does not, so it is a follow-up.
- **The proof's success rule (INV-001):** someone may argue the behaviour is unlikely. The proof exists to check this rather than assume it, and the fix is two sentences.

## Not checked
I ran no commands or tests and did not observe how the real Claude Code stores, fills in or reports registrations, including which output stream carries "already exists". I did not read the registry tests (`tests/cli/test_install_mcp_registry.py`) or the retired-server tests (`tests/cli/test_install_retired_mcp.py`), because none of these nine items depends on them.
