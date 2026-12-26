| Status | Result |
|---|---|
| DONE | Checked the fault-finder's nine open items against the plan, the source, the installer and the tests: six accepted, three qualified, none rejected. One new blocking finding. |
| NEXT | Apply the repair texts below on top of the agreed Round 2 repairs. |

Short names used below:
- **plan**: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- **source**: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md`
- **installer**: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`

## Round 3 positions

### INV-001: ACCEPT, Blocking (Decision)
Reason: Yes, the proof can end `proof: succeeded` while the installer's real add stores the key. The plan registers the test servers (plan:43) before the variable is exported (plan:45), but the installer only adds while the variable is set (plan:148, :151) and `claude` inherits it (installer:147). The plan records the stored text (plan:44, :52), but the success rule at plan:49 never uses it.

If Claude Code fills the variable in at add time, the key lands in the settings file while the guide and the message say it did not (plan:190, source:60, :68). How it really behaves is unknown, which is why the proof exists (source:50-56).

Goes into: new finding.

Repair: at plan:43, replace "Register it twice in the user's settings with the real program:" with:
> With `SC_PROOF_VALUE=made-up-proof-value` exported, as it is when the installer runs its add, register it twice in the user's settings with the real program:

In the same bullet, after "given as literal text", add:
> (in single quotes, so that the shell does not fill it in)

Replace plan:49 with:
> The proof succeeded only when the stored value of `proof-a`, read after that add, is exactly the text `${SC_PROOF_VALUE}`, `proof-a` wrote `made-up-proof-value` in the run with the variable set, and `proof-b` was started in the run with the variable unset.

Both changes are needed. Checking the stored text alone proves nothing if the variable was unset when the server was added.

### INV-002: QUALIFY, Medium
Reason: The gap is real. The agreed hedged sentence ("if the older registration held a typed key, the stored key was replaced by...") contains the words the new test looks for, so a build that hedges for a known typed key passes. It is not high: plan:152 as repaired states which sentence goes where, and a weak check cannot outrank the missing check we graded Medium.

Goes into: repair of C-003/C-004 (the replaced-key message).

Repair: in the new test added after plan:142, in the typed-key case, after "and not `made-up-old-value`", add:
> The output does not hold "if the older registration held".

### INV-003: ACCEPT, Medium
Reason: Neither case of the new test reaches the "unknown" answer. The one existing project-settings test (`/home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_mcp_tavily.py:321-344`) checks only which settings the removal targets, so a build that prints the definite sentence for a project entry passes.

Goes into: repair of C-003/C-004.

Repair: add to the same test:
> A third case, where `claude mcp get` reports `Scope: Project config` and the user's own entry of the same name holds `NAME` = `made-up-old-value`, prints "if the older registration held a typed key" and not `made-up-old-value`.

The user entry matters. Without it, a build that ignores the reported settings location would find no entry, hedge by accident and pass.

### INV-004: ACCEPT, Medium
Reason: The installer looks for "already exists" only in the error output (installer:470), and plan:72 keeps that. The agreed record says "error text", which a merged log satisfies without showing which output carried it. A wrong guess makes every rerun report failure, loudly and with nothing lost.

Goes into: repair of C-009 (the stored gateway entry).

Repair: in the bullet after plan:46, replace "and the second call's exit code and error text" with:
> and the second call's exit code, standard output and error output, each kept apart

Append to the agreed addition at plan:72:
> The "already exists" text is looked for in the output that carried it, and the test fake puts it there.

### INV-005: ACCEPT, Medium
Reason: The agreed addition to plan:52 demands a stored `proof-sse` entry, while the agreed addition to plan:72 allows that there is none. If the add is refused, the criterion cannot be met.

Goes into: repair of C-009.

Repair: replace the agreed sentence appended to plan:52 with:
> With `succeeded` or `failed` it also holds the stored `proof-sse` entry, or says why none was stored, and, when the second add ran, its exit code and its two outputs.

### INV-006: ACCEPT, Medium
Reason: "Set and not empty" is stated at plan:148 and source:60, but no case at plan:135-142 sets an empty value. A build that only checks that the name exists would pass, then remove a working entry and register a reference to nothing.

Goes into: new finding (same kind as C-003: behaviour stated, check missing).

Repair: at plan:136, replace "(both servers)" with:
> (both servers; each with the variable unset and with it set to an empty string)

No new test, so the count of nine holds. The new case fails on today's code because an empty value leads to the key prompt (installer:694-699), which the test forbids.

### INV-007: QUALIFY, Medium, separate follow-up
Reason: The re-register line does print the old command and its arguments (installer:1184-1192). Stored environment values are not part of it (installer:606-621), so a key shows only if someone typed it into an argument by hand.

The behaviour is unchanged by this work and matches none of the source's audit statements (source:19-24). The source's aim is keys out of every command (source:15), so this is outside this part.

The proposed fix is also incomplete: web-address servers print their header values on the same line (installer:1160-1171).

Goes into: follow-up, recorded in the plan only. No code change and no new issue.

Repair: append to plan:32:
> Also not part of this work: the re-register line prints an older entry's command, arguments or headers as it does today (`src/superclaude/cli/install_mcp.py:1184-1192`), so a key typed into one of them by hand would be printed. It stays a follow-up.

### INV-008: ACCEPT, Medium
Reason: The agreed record file can be satisfied by saying the log has not arrived, and plan:31 does not list that file for the pull request. The folder-wide run required at source:128 could stay unrun without a reader seeing it.

Goes into: repair of C-006 (the folder-wide run).

Repair: in plan:31, after "the passing run `./artifacts/t6-passing.md`,", insert:
> the folder-wide run `./artifacts/t6-acceptance.md` (write "not run" when no log has arrived),

### INV-009: QUALIFY, Medium
Reason: Both faults are real. A value that points at another variable would be called a typed key, and an `env` that is not an object would crash before the removal (installer:756-757, :1442). The proposed rule is wrong for one case: `${NAME:-x}` carries a fallback value that can itself be a typed key, so calling it "no typed key" can hide a real replacement. Treating it as unknown is never false.

Goes into: repair of C-003/C-004.

Repair: in the corrected plan:152 text, replace the three answer definitions with:
> typed key (its `env` is an object whose value for `NAME` is non-empty text that does not start with `${`), no typed key (the entry was read and has no `env`, no `NAME`, an empty value or exactly `${NAME}`), or unknown (another or unrecognised scope, an entry that was not found or could not be read, an `env` that is not an object, a value that is not text, or any other value that starts with `${`)

## Items where I expect disagreement
- **INV-001:** someone may call it unlikely that Claude Code fills the variable in at add time. Nobody has observed it either way, and the proof is there to settle exactly that. With it, there are three blocking findings, not two.
- **INV-002:** the fault-finder rates it high; I rate it Medium. The one-line repair is the same either way.
- **INV-007:** a strict reader could apply the coordinator's "no key or token value in any ... log line" (source:200) to this output. I read it as a rule for this work's commands, tests and records, as plan:24 does. If it covers product output, the fix must handle headers too.
- **INV-009:** I reject the proposed "anything starting with `${` is not a typed key".

## Not checked
I ran no commands or tests and changed no file. I did not observe how the real Claude Code program fills in, stores or reports a registration. I did not look at Windows. All grades that depend on Claude Code's behaviour are from reading the plan and code only.
