# What this plan did not build

This plan delivers detection and reporting only. Three acceptance criteria of issue 1264 are open
after it. The reason is the same for all three: the three owner questions named in the plan's
Constraints are unanswered (may a program press Escape in a busy session; are sessions a person
started acted on or only reported; who sends), and the coordinator wrote on 2026-12-25 (message
msg_e312fe604157, quoted in the Constraints): "Build no sender and change no rule until his
answers arrive, which I send you word for word."

The pull request for this plan therefore refers to the issue and does not close it, because
these three criteria are open.

## The three criteria

**Pressing Escape and sending a resume prompt, with a limit per incident (REQ-1264002).** The
criterion asks that a confirmed hung session gets Escape once or twice and then a resume prompt,
that the result and the evidence are recorded, and that there is a limit per incident with a
report when the limit is reached. This is not built: this plan adds no program that answers a mark
by sending Escape or a resume prompt to the marked session, and no limit per incident for such
attempts. This does not mean that nothing is sent. A confirmed mark can make the existing change
watcher send its wake message to the Run's coordinator
(`src/superclaude/cli/coord_watch/send.py` lines 3 and 4). The hang test program carried over by
Task 1 sends Escape and types a resume prompt into the throwaway session it starts itself
(`tests/skills/api_retry_hang_harness.py` lines 645 and 677). Reason: the
three owner questions are unanswered and the coordinator's order above forbids a sender until
they are answered.

**The narrow exception in the worker contract, with its regression test (REQ-1264004).** The
criterion asks that the worker contract defines a narrow exception for a session that is busy in
a retry, keeps the separate rule for a session at an idle prompt, and that a contract test and
detector tests show both cases. This is not built: this plan does not edit
`src/superclaude/core/WORKER-CONTRACT.md`,
`src/superclaude/skills/sc-coordinator-protocol/SKILL.md` or
`src/superclaude/commands/coordinator.md`, and it adds no regression test for such an exception.
The detector tests it does add (`tests/sweep/test_api_retry.py`) check when a session is marked,
not when something may be typed into it. Reason:
the three owner questions are unanswered and the coordinator's order above forbids a rule change
until they are answered.

**The supervised live run and the owner's go for switching a sender on (REQ-1264007).** The
criterion asks for one supervised live run on a real hang that shows Escape and the resume prompt
bring a session back to accepting instructions, and says that switching the sender on needs the
owner's go in chat. This is not built: this plan adds no sender of Escape and resume prompts, so
there is none to switch on and the owner's go for it is still open. This plan also made no
supervised live run on a real hang. The captures carried over by Task 1 come from a Claude Code
session run against a scripted stand-in gateway
(`tests/skills/fixtures/api_retry_hang/PROVENANCE.md` line 9), so they are not that run. Reason: the three owner questions are unanswered and the coordinator's order above
forbids a sender until they are answered.

## What Task 1 found that a later sender plan needs

Copied from `./artifacts/t1-escape-reaction.md`, section "Scenario `silent` (every request is
accepted and never answered)". Capture files named without a folder are in
`tests/skills/fixtures/api_retry_hang/`. The captures are from the second run of the hang test
program on 2026-12-25 with Claude Code 2.1.358.

- **What one Escape did to the session stuck on a never-answered request.** It returned the
  session to a prompt. Two Escapes were sent, at 06:21:40.850 and 06:21:46.057
  (`silent-result.json` lines 126 to 141), because the test program of that run waited for a log
  record and Escape writes none (`PROVENANCE.md` line 17). The first alone ended the busy state:
  the redraw after it no longer offers `esc to interrupt` (`silent-3-after-escape.pty` line 29),
  and the hint `esc again to clear` comes only after that (line 30), as the answer to the second
  Escape. The terminal bytes stopped changing 0.2 seconds after the first Escape
  (`silent-result.json` line 130).
- **It wrote no log record.** The log gained no record after the Escapes
  (`silent-result.json` lines 131 and 138): `silent-after-escape.jsonl`, saved before the resume
  prompt was typed, is byte-identical to `silent-session.jsonl` (`PROVENANCE.md` line 20). So the
  log saved at that point holds no sign of the Escapes.
- **What the input box held afterwards.** The prompt was not empty: the text of the original
  request, `Reply with the single word OK.`, was back in the input box
  (`silent-3-after-escape.pty` lines 29 to 31).
- **What happened to the resume prompt typed after it.** It was answered
  (`silent-result.json` line 142), but it was added to the request text that Escape had put back:
  the `user` record at 06:21:53.066 reads `Reply with the single word OK.[coordinator] The model
  request was stuck in a retry and was interrupted. Continue the task you were doing.`
  (`silent-final.jsonl` line 21), and the `assistant` record with model `claude-opus-5-6` follows
  at 06:21:53.103 (line 28). So in this run the old request text was sent again in front of the
  resume prompt. These captures do not show whether clearing the input box first avoids
  that.

Limits of these facts: one run, one client version, a scripted gateway. In the `error` scenario
the session was already at a prompt when Escape was sent (`error-3-after-escape.pty` lines 40 to
42), so that scenario shows nothing about Escape in a busy session.
