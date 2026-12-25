# Task 27 result: design checks DC-1 and DC-11 (2026-12-23)

## DC-1: can a turn limit bound an Agent call in time?

No. `maxTurns` bounds the number of turns, not the time (https://code.claude.com/docs/en/sub-agents; a call that hits it comes back marked partial). No time limit was found in the part of that page that was read. Allowances stay enforced after the reply arrives (design DC-1 fallback); the skill reports a partial reply as `incomplete`. Stage P records the overrun.

## DC-11: may the skill write reply files with the Write tool?

Yes. The Write tool creates the missing `staging/` folder and `accept` takes any plain file in it, so Task 13 needs no `accept --reply-stdin`.

Not verified: no live run, so permission prompts for an output folder outside the working directory are untested. The calling model retypes each reply, so an exact copy is not guaranteed.
