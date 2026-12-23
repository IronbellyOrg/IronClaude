# Wave 5: Watch the worker

Owner: issue 716 (the coordinator waves); the Decide step of this wave is issue 1623.
Template: templates/escalation.md
Commands: `superclaude asks decide build`, `route`, `reply-text`, `delivered`, `sent`, the four `shadow-` ones of the last section, and `orca orchestration reply`.
Ends when: every worker question is answered by rule, shown to the person with its draft (held back during the shadow trial, below), or sits in a filed escalation; the coordinator answers none of the worker's permission prompts.

Do this for each `[ASK-RELAY] <ask id>` message of this wake:

- Trigger: the trigger is a newly relayed ask, never the outstanding list or the old backlog.
- Show the relay to the person first, word for word, as the worker contract already requires.
- The class of the ask is its ledger category:

| Class (category) | What you do |
|---|---|
| F (`fact`) | No Decide run: look the answer up and reply with `superclaude asks decide reply-text <ask id> --kind fact` and a cited source. |
| P (`prior-answer`) | As class D; show the owner's earlier words beside the new question; never reuse the earlier answer yourself. |
| D (`open-decision`, and the default when unsure) | One `v0` run. |
| H (`high-stakes`) | One `v0` run; a rule never answers it. |
| N (`owner-only`) | No Decide run. |

- A relay whose worktree is the Coordinator checkout is shown to the person and never run through Decide (the loop guard).
- Only the single-model `v0` runs for now. `build` writes it for every category and refuses `--depth` (`depth_not_ready`): the quick, `standard` and `deep` runs are switched off, so there is no rerun at another depth, and a person who asks for one is told it is switched off.
- A result with `verified: false` is never relayed as an owner label or as class P evidence.
- For class P, D or H, run `superclaude asks decide build <ask id>`. When it refuses, stop there: the question goes to the person as today, with no draft. A refusal of `no_worktree` or `worktree_gone` goes the same way with that token as its reason, because Decide must never read another checkout.
- Otherwise start one one-shot subagent (general-purpose). Its brief: run `/sc:decide` on the printed `request.json` through the Skill tool and return only the run folder path. The brief also says that it never sets `CLAUDE_CODE_SUBAGENT_MODEL` or a remapping spawn hook, and that it starts only after the Decide seat files are installed. The question may cite a file that is only in the worker's branch, so the checkout root of that run is the `worktree` folder that `build` printed: it reads the question's files there, and the absolute `output_dir` stays in the Coordinator checkout.
- Run `superclaude asks decide route <ask id> --run-dir <folder>`. Add `--live` only when the owner's own chat words that allow live answering are recorded word for word in your run notes. Until then every result is a draft: show it to the person labelled "a recommendation, not an owner decision".
- On `answer`, send `reply_text` with `orca orchestration reply --id <message id>`. The reply id is the id of the worker's `question` message as `check` shows it. Tell the person in one line. Only after the send succeeded, run `superclaude asks decide delivered <ask id> --run-dir <folder> --message-id <message id>`. When that id is not known, send nothing, run no `delivered` and relay the ask to the person.
- On `escalate`, give the person Decide's pick and rationale as a draft, using `templates/escalation.md`.
- Never answer a screen question, a Ruling, a grant row, a plan approval or a permission prompt.
- Never run Decide twice for one ask id and pipeline; `build` refuses it once `route` has recorded a result, so after an interruption before `route`, reuse the run folder `build` printed and do not build again.
- A question of fact may instead be answered with `superclaude asks decide reply-text --kind fact` and a cited source. An owner answer that overrules a sent Decide answer is sent with `--kind owner`.
- Neither a fact reply nor an owner reply needs the owner's live words; only a Decide answer waits for them.
- Whenever you show the outstanding decisions, print `superclaude asks decide sent --since <the time of your previous owner report, kept in your run notes>` right after them. It lists routed answers that have no recorded send under their own heading, so none is lost.
- The rule itself is the section "Routing a Decide result" of `docs/reference/decision-ledger.md`.
- Plain owner replies with no `q-` code: record and refusal handling follow the "Plain owner replies" bullet in `~/.claude/WORKER-CONTRACT.md`.

## Shadow trial beside the person (issue 917)

The trial is shipped switched off, because one run of each pair would always be empty. First run `superclaude asks decide shadow-status`. On `off` skip this section. On `on` it covers each newly relayed ask and, where it disagrees with the rules above, it wins; the loop guard above still holds.

- After the relay has been shown to the person, run `superclaude asks decide shadow-pair <ask id>` for its class and pair of depths. The person's answer goes to the worker at once and is never delayed by the trial.
- Classes F, P, D and H: start the two decision runs of the pair in parallel, one `build --depth <d>` and one one-shot subagent each (briefed as above), then `route` without `--live`. The pair replaces the ask's normal Decide run, whose depth is one of the two, and no third run is built, so no `deep` rerun. Each run folder is named with its depth, so the two never share one. A fact reply stays yours to give, as above.
- Class N, and a fact ask that `build` refuses with `fewer_than_two_options`: start no run; the row is written with empty runs. Any other refusal also starts no run.
- The results are held until the person has answered. During the trial they are never relayed to the worker and never shown to the person as an answer.
- Until the person has answered, show no pick and no rationale, even on `escalate`. Once a run has a result, tell the person in one line that a Decide draft exists and is held back until they answer.
- Once the person has answered, map their chat words to an option id with `superclaude asks decide shadow-map <ask id> --option <id>`; use `other` when the words name no option or are unclear, so the human column is filled one way.
- Right after the person's answer and after `shadow-map` (so the draft cannot change the mapping), show the draft itself: each run's pick and rationale, labelled with its depth and "a recommendation, not an owner decision", a `quick` one also marked "unverified, no evidence checks run". A run still going is shown when it finishes.
- Then, when you give up on a pair member that has a run folder but no `decided` line, first run `superclaude asks decide route <ask id> --run-dir <folder> --timed-out` for that member.
- Only then run `superclaude asks decide shadow-record <ask id> --worktree <the worker's checkout> --login <its GitHub login>`, only when every pair member has a `decided` line or you have decided to give up on a member that was never built (then with `--give-up`). The checkout is the `worktree` folder `build` printed, or with no run the one git lists for the ask's worktree name. The worker's normal commit and pull request carry the file.
