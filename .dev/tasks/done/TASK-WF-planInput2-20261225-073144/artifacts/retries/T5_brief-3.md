pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 5: Record that the sender, the rule exception and the supervised live run are not built
Acceptance criteria ids: T5.AC1 to T5.AC3, one per bullet below, in order.
Acceptance criteria:
- `./artifacts/t5-not-built.md` holds the three paragraphs, each with the words `not built` and the reason, and the Escape facts with the capture file each one was read from.
- The file states that the pull request for this plan refers to the issue and does not close it, because these three criteria are open.
- `git status --short` after this task shows no change outside this package's `./artifacts/` folder that this task made.
Steps:
1. Keep the existing `./artifacts/t5-not-built.md` and make only the five replacements below. Re-wrap lines freely. Keep the title, the opening paragraphs, the pull request sentence, all headings, each description of what a criterion asks, and all three "Reason:" sentences word for word.

2. In the REQ-1264002 paragraph, replace everything from "This is not built: the sweep and change watcher code" through "never into a working session." with:

   > This is not built: this plan adds no program that answers a mark by sending Escape or a resume prompt to the marked session, and no limit per incident for such attempts. This does not mean that nothing is sent. A confirmed mark can make the existing change watcher send its wake message to the Run's coordinator (`src/superclaude/cli/coord_watch/send.py` lines 3 and 4). The hang test program carried over by Task 1 sends Escape and types a resume prompt into the throwaway session it starts itself (`tests/skills/api_retry_hang_harness.py` lines 645 and 677).

   Do not use the reviewer's suggested wording "sends nothing to the stuck session". The coordinator's own session is also a row the watcher handles (src/superclaude/cli/coord_watch/changes.py:265), so the stuck session could be the one that receives the wake. Also do not write "types into no terminal": this code does not show how Orca delivers the message.

3. In the REQ-1264004 paragraph, replace everything from "This is not built:" up to, but not including, "Reason:" with:

   > This is not built: this plan does not edit `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` or `src/superclaude/commands/coordinator.md`, and it adds no regression test for such an exception. The detector tests it does add (`tests/sweep/test_api_retry.py`) check when a session is marked, not when something may be typed into it.

4. In the REQ-1264007 paragraph, replace everything from "This is not built:" up to, but not including, "Reason:" with:

   > This is not built: this plan adds no sender of Escape and resume prompts, so there is none to switch on and the owner's go for it is still open. This plan also made no supervised live run on a real hang. The captures carried over by Task 1 come from a Claude Code session run against a scripted stand-in gateway (`tests/skills/fixtures/api_retry_hang/PROVENANCE.md` line 9), so they are not that run.

5. In the section on what Task 1 found, make two replacements and leave every other sentence, number and file reference unchanged.
   - In the "It wrote no log record" bullet, replace the whole text after the bold label with:

     > The log gained no record after the Escapes (`silent-result.json` lines 131 and 138): `silent-after-escape.jsonl`, saved before the resume prompt was typed, is byte-identical to `silent-session.jsonl` (`PROVENANCE.md` line 20). So the log saved at that point holds no sign of the Escapes.

   - In the resume prompt bullet, replace "Whether clearing the input box first avoids that was not tested." with:

     > These captures do not show whether clearing the input box first avoids that.

6. Check the result. Run `grep -nEi "nothing|never|only|unchanged|\bno\b|\bnot\b|\bnone\b"` on the file. Every hit must be wording given above or a sentence kept from attempt 2. Confirm these phrases are gone: "sends nothing", "presses no key", "types into no terminal", "no contract test", "there is no sender", "incident counter", "The only code", "gave no sign", "was not tested".

7. Confirm that `not built` and a "Reason:" sentence appear in each of the three paragraphs, and that each of the four Escape bullets still names its capture file. Then run `git status --short` and compare it with the state before the task: the only change this task made must be inside the package's `./artifacts/` folder.

differs-by: The file stops describing what the sweep and watcher code never does. Each "not built" sentence denies only the exact missing item, and the file states openly what does send messages or keys.
