# Wave 5: Watch the worker

Owner: issue 716 (the coordinator waves); the Decide step of this wave is issue 1623.
Template: templates/escalation.md
Commands: `superclaude asks decide build`, `route`, `reply-text`, `sent`, and `orca orchestration reply`.
Ends when: every worker question is answered by rule, shown to the person with its draft, or sits in a filed escalation; the coordinator answers none of the worker's permission prompts.

Do this for each `[ASK-RELAY] <ask id>` message of this wake:

- Trigger: the trigger is a newly relayed ask, never the outstanding list or the old backlog.
- Show the relay to the person first, word for word, as the worker contract already requires.
- Run `superclaude asks decide build <ask id>`. When it refuses, stop there: the question goes to the person as today, with no draft.
- Otherwise start one one-shot subagent (general-purpose). Its brief: run `/sc:decide` on the printed `request.json` through the Skill tool and return only the run folder path.
- Run `superclaude asks decide route <ask id> --run-dir <folder>`. Add `--live` only when the owner's own chat words that allow live answering are recorded word for word in your run notes. Until then every result is a draft: show it to the person labelled "a recommendation, not an owner decision".
- On `answer`, send `reply_text` with `orca orchestration reply --id <message id>`. The reply id is the id of the worker's `question` message as `check` shows it. Tell the person in one line. When that id is not known, send nothing and relay the ask to the person.
- On `escalate`, give the person Decide's pick and rationale as a draft, using `templates/escalation.md`.
- Never answer a screen question, a Ruling, a grant row, a plan approval or a permission prompt.
- Never run Decide twice for one ask id; `build` refuses it once `route` has recorded a result, so after an interruption before `route`, reuse the run folder `build` printed and do not build again.
- A question of fact may instead be answered with `superclaude asks decide reply-text --kind fact` and a cited source. An owner answer that overrules a sent Decide answer is sent with `--kind owner`.
- Neither a fact reply nor an owner reply needs the owner's live words; only a Decide answer waits for them.
- Whenever you show the outstanding decisions, print `superclaude asks decide sent --since <the time of your previous owner report, kept in your run notes>` right after them.
- The rule itself is the section "Routing a Decide result" of `docs/reference/decision-ledger.md`.
