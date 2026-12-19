# Process evaluation: how the issue 409 decision review went, and why the first summary was useless

Written 2026-11-27 by the Coordinator session after the owner asked for an honest evaluation. Facts here come from this session's own record; where I did not verify something it says so.

## 1. What the owner asked for, in order, and what each prompt did

| # | Owner prompt (shortened) | What it did to the work |
|---|---|---|
| 1 | Review the alignments and open decisions of issue 409. Scan related issues and recent PRs to find which are already decided or locked in. Edit the issue to record them or remove them. For the rest, spawn one small agent each to debate adversarially. List the recommendations, the broader context and the implications for this and related issues. | Good: five clear stages and a named output. Gaps: it never defined what counts as "decided" (an owner answer? a default an agent accepted? an inference?), never named the format of the final report ("list the recommendations" invites a list), and allowed an edit of a public issue before the debates ran. |
| 2 | Organize these again. For each: the actual decision, why we are making it, the recommendation, your validation, the implications, and the pros and cons of every option debated, validated against the recommendation. | This is the prompt that produced a usable result. It named the missing parts of a decision card. It also exposed that my first report was a list of conclusions, which a person cannot decide from. |
| 3 | Decision 1: if Q17 were lifted, the brainstorm refactored to our needs and issue 727 picked a store early, re-evaluate. Plus a pasted analysis of Q9. | Two effects. It asked for a what-if (a sensitivity check), which changed the recommendation from "E" to a staged "D". The paste also showed that Q9 and Q17 are agent-accepted defaults, which exposed my labelling error (section 3a). |
| 4 | Evaluate the process and compare it to the useless summary. Produce a full context package. Spawn a session to brainstorm a repeatable pipeline and file a feature issue. | This document and the handoff package. |

## 2. What I actually did, in order (information discovery and reasoning)

1. Read issue 409 (30 KB body, 11 comments) from the fork with `gh`.
2. Read the issues it depends on: 706 (remaining work), 604 (remote fleet), 534 and 339 (the sweep), 423 (Orchestrator v2), 450 and 444, 606, then 727 (two-way dashboard roadmap), 726, 718, 716 and 717.
3. Found the owner's decision record on `origin/integration`: `.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md` and `owner-answers.md` (questions Q1 to Q41), the 2026-11-08, 11, 12 and 16 decision files, and the central list `.dev/research/open-decisions-20261115/OPEN-DECISIONS.md`.
4. Read the code that the decisions touch: the observer's adapter allow-list, the sweep's JSON builder, the watcher's status command.
5. Mapped each of the 10 alignment items to the evidence and sorted them: 5 decided, 1 not this issue's, 4 open.
6. Saved an evidence pack and a shared brief to disk and spawned 5 Sonnet agents, one debate each.
7. Read the 5 debate files, spot-checked a few claims (design branch identical on integration), re-read the live issue, edited it, saved a backup of the old body.
8. Wrote the first summary (see `04-COUNTEREXAMPLE-original-summary.md`).
9. After the owner's prompts: rewrote as decision cards, ran the what-if, found and fixed the labelling error, merged around a concurrent edit by another session.

## 3. What worked

- **Reading the whole decision record first.** It found that 6 of the 10 items had owner answers or rulings already (Q3, Q14, Q15, Q16, Q19, the 2026-11-22 ruling, the 2026-11-25 direction). Without it the debates would have re-asked settled questions.
- **Saving state to disk before acting.** The old body was backed up; the live body was re-read before each publish. That re-read caught a concurrent edit at 14:36 UTC by another session, so I merged instead of overwriting it.
- **Independent verification of one load-bearing claim.** The design-branch debate said all files were identical on `integration`. I compared blob ids myself (407 of 407 identical), which showed the question's premise ("not merged") was false for the content.
- **The owner's cross-check.** The pasted Q9 analysis was an independent line of evidence that caught an error I had not.

## 4. What failed

a) **I treated agent-accepted defaults as owner decisions.** The decision record's own legend says: ACCEPTED = a debated recommendation accepted for the agent (reversible, no grant, not an owner answer). Q9, Q11, Q17 and Q18 are ACCEPTED. I wrote "owner accepted" in the shared brief, in the public issue edit, and in my replies. The legend was in the file I read; I did not carry it into my own vocabulary. Consequences: (1) the debaters were told these were binding rulings, and Decision 1's verdict ("E, 75%") leaned on "Q17 and Q9 block it"; (2) the public issue said "decided" for about 1.3 hours until corrected; (3) the owner had to find it.

b) **The "debates" were weak as debates.** One small agent played every advocate against itself (one model's views, correlated). They were briefed with my classification of what was decided, so they were not blind. Each ran about 2 minutes. Nobody checked their claims except me, and I checked only about 4 of roughly 40 (adapter allow-list, `status --json`, no session link in Orca's skill file, branch identity). Some positions were straw men: in Decision 1 "nobody defended C". The Decision 9 agent could not find "Q21" and used my brief's claim anyway (it marked it UNVERIFIED, which was the honest move).

c) **The first summary compressed a decision deliverable to fit a chat length rule.** My output style caps normal answers at about 10 lines. I applied it to a task whose purpose was to let a person decide. I took "list the recommendations" literally and removed the decision statement, the reason, the options, the pros and cons, the validation and the flip conditions. I also left internal codes (Q17, "item 9", "D") unexplained, which the same style forbids.

d) **The deliverable existed only in chat.** The substance was spread over five debate files with five different structures, about 4,400 words in total. To decide, the owner would have had to open all five.

e) **Five decisions were bundled into one yes/no.** The closing question asked "accept all five?" That violates the one-decision-at-a-time rule and gives the owner no way to accept three and reject two without writing a custom reply.

f) **I recorded inferences as decisions in a public issue.** Item 2 ("settled by consequence") was my reading of an owner ruling. I flagged it as an inference in the text, but still listed it under "decided".

## 5. Original summary versus the final result

| Dimension | Original summary | Final result |
|---|---|---|
| Length | about 330 words for 5 decisions | about 2,000 words for 5 decisions, plus a revised Decision 1 |
| States the decision to be made | No. It started from the recommendation | Yes, one paragraph per decision |
| Says why the decision is being made now | No | Yes |
| Options | Not shown | All options debated, each with for and against |
| Validation of the recommendation | One clause ("I checked...") for one of five | Per decision: why it beats each alternative, and what I checked myself |
| Implications | None in the summary | Per decision, naming each related issue |
| What would change the answer | None | Per decision |
| Authority of each premise | Wrong (agent defaults called owner decisions) | Corrected, with labels |
| Terms explained | No (Q17, Q9, "item 9", "727 storage work") | Mostly yes |
| Can a blind person decide from it | No | Yes |
| Decision format | One bundled yes/no | Per decision, with answer lines |
| Durable on disk | No | Yes, in the exemplar |

The original cost the owner two extra rounds and still contained the labelling error. The research behind both versions was identical; the difference is presentation, one verification step I skipped (authority labels), and the absence of a definition of done.

## 6. Root causes (for the pipeline spec)

1. **No definition of done.** Nothing said "a person who has not seen this can decide from it alone". Without that test, a list of conclusions looks complete.
2. **No fixed output schema.** The deliverable's shape was chosen at the end, under a chat length rule.
3. **No authority vocabulary.** Every source of a premise needs a label (owner answer, owner ruling, owner direction, agent-accepted default, agent triage, inference, unverified), and a premise may only be called "decided" when its label is an owner one.
4. **Debate design.** A self-debate by one agent that has been primed with the answer is not adversarial. Advocates need isolated briefs, and a separate judge and a separate verifier should exist.
5. **No claim verification gate.** Agent claims about files and lines went into the result mostly unchecked.
6. **Edit before review.** A public record was edited before the owner saw the reasoning.
7. **No sensitivity step.** The what-if ("if X changes, which option wins?") produced the most useful change in the whole session, and it came only because the owner asked for it.
