model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

Short names used below:
- `review-2.md` = /home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/retries/T5/review-2.md
- `attempt-2.diff` = attempt-2.diff in the same folder
- Source paths are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1264

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | Both attempts explained "not built" with a broad claim about everything the code does. Attempt 2 still says the watcher "sends nothing to a session" (attempt-2.diff:25-26). The watcher sends a wake event to the Run's coordinator (review-2.md:6, src/superclaude/cli/coord_watch/send.py:3-4). Four more sentences have the same fault. (1) "no contract test was added" (attempt-2.diff:38), although contract tests did gain the new field (tests/sweep/test_watch_contract.py:122, tests/sweep/test_cli_contract.py:987). (2) "there is no sender to run" (attempt-2.diff:45), although a wake sender exists (src/superclaude/cli/coord_watch/send.py:32). (3) "the session log therefore gave no sign of the Escape" (attempt-2.diff:67), which is only shown for the log saved before the resume prompt. The final log shows the old request text joined to the resume prompt (tests/skills/fixtures/api_retry_hang/silent-final.jsonl:21). (4) "was not tested" (attempt-2.diff:77), which is wider than these captures can show. | Replace these sentences with statements limited to the missing item itself. Name what does send something. Keep the three paragraphs, the words `not built`, the reasons and the capture references. |
| T5.AC2 | Not missed: met in attempt 2 (review-2.md:3, attempt-2.diff:17-18). | None. Keep the sentence word for word. |
| T5.AC3 | Not missed: met in attempt 2 (review-2.md:4). | None. Edit only `./artifacts/t5-not-built.md`. |

differs-by: The file stops describing what the sweep and watcher code never does. Each "not built" sentence denies only the exact missing item, and the file states openly what does send messages or keys.

steps:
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

I had no shell, so I did not run git or a byte comparison. The "does not edit" claim rests on the Task 4 review record. The "byte-identical" claim rests on tests/skills/fixtures/api_retry_hang/PROVENANCE.md:20.
