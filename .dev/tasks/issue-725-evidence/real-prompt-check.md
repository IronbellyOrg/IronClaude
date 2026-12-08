# Real-prompt check for WC-18 (issue 725, follow-up issue 1091)

Read-only checks. No session was started, nothing was installed, and `~/.claude` was not touched.

## Read 1: 2026-12-08 16:59 UTC (checkout `199aa3860`, level with origin/integration)

Commands and what they printed:

| Check | Command | Result |
|---|---|---|
| Installed contract date | `ls -l --time-style=long-iso ~/.claude/WORKER-CONTRACT.md` | `2026-11-27 01:01`, 67040 bytes |
| WC-18 in installed contract | `grep -c 'WC-18' ~/.claude/WORKER-CONTRACT.md` | `0` |
| Opening sentence in installed contract | `grep -c 'Rule WC-18 (peer coordinator question, read-only) applies to every duty listed in this subsection.' ~/.claude/WORKER-CONTRACT.md` | `0` |
| WC-18 in source contract | same `grep -c` on `src/superclaude/core/WORKER-CONTRACT.md` | `7` |
| Opening sentence in source contract | same sentence, same file | `1` |
| Installed against source | `diff -q ~/.claude/WORKER-CONTRACT.md src/superclaude/core/WORKER-CONTRACT.md` | the files differ |
| Launch prompt file | `ls -l --time-style=long-iso /usr/local/bin/coordinator-ensure` | `2026-12-06 17:58`, owned by root |
| Pointer in launch prompt | `grep -n 'WORKER-CONTRACT.md section 4' /usr/local/bin/coordinator-ensure` | line 41 of `PROMPT_TEMPLATE`: "Read ~/.claude/WORKER-CONTRACT.md section 4, "Issue pipeline duties", and follow it exactly" |

### What this shows

- The launch prompt points at the right place: the "Issue pipeline duties" subsection, which in the merged source opens with the WC-18 sentence. (The Coder coordinator quoted this as line 37; in the installed file it is line 41.)
- The installed contract a coordinator would read today does not contain WC-18 or that opening sentence. It is the 2026-11-27 copy. The merged contract has not reached the installed copy.

### Verdict for Read 1: NOT passed

The pointer is present, but the installed contract lacks WC-18, so a coordinator launched now would not receive the rule. What is missing is outside this repository: the pick-up of the merged contract into the installed `~/.claude` copy, which comes with the Coder template update.

## Read 2: 2026-12-08 19:20 UTC (same checkout, `199aa3860`), run on the owner's chat word "yes, redo the read, append the evidence, open the doc only PR"

The coordinator's earlier word was that it would say when the installed contract had WC-18. It had not said so when this read ran, and the read shows the pick-up has not happened.

| Check | Result |
|---|---|
| Installed contract date | `2026-11-27 01:01`, 67040 bytes (unchanged since Read 1) |
| WC-18 in installed contract | `0` |
| Opening sentence in installed contract | `0` |
| Installed against source | the files differ |
| `/usr/local/bin/coordinator-ensure` | `2026-12-06 17:58`, root-owned, unchanged since Read 1; line 41 still says: Read ~/.claude/WORKER-CONTRACT.md section 4, "Issue pipeline duties", and follow it exactly |

Rendered launch prompt (lines 39 to 41 of `PROMPT_TEMPLATE` with `{repo}` replaced by `IronClaude` by plain text substitution; no session was started and no Orca call was made). What it establishes: it names the session `COORD-IronClaude`, tells the coordinator to read `~/.claude/WORKER-CONTRACT.md` section 4, "Issue pipeline duties", and follow it exactly, and says the authorization does not allow a push, merge or issue write without a person's typed go in chat. It does not mention WC-18 itself; the rule reaches the coordinator only through the contract the prompt points at.

### Verdict for Read 2: NOT passed

The prompt pointer is correct, but the installed contract that pointer leads to still lacks WC-18 and the opening sentence. The real-prompt criterion of issue 1091 is not met by this file. What would pass it: the installed `~/.claude/WORKER-CONTRACT.md` containing both (`grep -c` of at least 1 each) and `diff -q` against the source contract printing nothing or only differences the owner accepts. That needs the Coder template update, which is outside this repository. A third read is to be appended below when it has happened.

## Read 3: pending
