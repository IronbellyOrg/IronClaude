# Wave 9: Return contract

The result block is built by issue 784 (item C3 of issue 716).

Purpose: print one result block last, also after a stop.
Commands: none
Template: none
Ends when: one result is printed that says what was done, what is left and what waits on a person.

## The result block

Print it once for each issue's workflow, as the last thing the session prints, when the workflow ends and also when the session stops early. It is a separate coordinator block in the style of the `/sc:closeout` result. It is not the JSON of the FR-26 verbs and not a copy of the closeout fields. Print exactly these five keys under one root key and add none:

```yaml
coordinator_return:
  issue: <number or null>
  pr: <number or null>
  outcome: complete | partial | stopped
  escalations: ["<item>: <one sentence: why it waits on a person, and the one next step>"]
  stop: <STOP code or null>
```

## Fields

- `outcome: complete`: the issue's workflow settled and nothing waits on a person. `escalations` is `[]` and `stop` is `null`.
- `outcome: partial`: work is left. The closeout hand-back of work that is not done (issue 771) feeds this value, and so does a worker that is not settled (issue 800). Every item that waits on a person has one sentence in `escalations`.
- `outcome: stopped`: the session stopped early. The block is still printed, `stop` holds the STOP code that fired and `escalations` says what a person must do. Until issue 783 defines the stop codes, `stop` is one of the codes in the error table of `SKILL.md`.
- `issue`: the issue number, or `null` only when the session stops at startup before any issue was identified (the command takes no arguments, so a failed guide load comes first); then `outcome` is `stopped`.
- `pr`: the pull request number, or `null` when none was opened.
- `escalations`: written as the `escalations` list of the `/sc:closeout` result (section 3.3 of `docs/designs/sc-closeout.md`). A person answers in chat, by a dashboard response or through the coordinator relay.

## Not in the block yet

The `round` field waits for issue 799 (hand-back rounds). The Run id field is left out: the startup step of issue 786 adds no field to the block, and no Run id field is to be added. Do not add the `round` field before issue 799 lands. The contract each worker keeps of its own (issue 954) is a different record and is not defined here.
