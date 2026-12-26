FILE: src/superclaude/skills/sc-adversarial-protocol/refs/scoring-protocol.md
LINES: 321
RANGES: 1-321
PLACES:
- none

FILE: src/superclaude/skills/sc-adversarial-protocol/scripts/validate_scoring.py
LINES: 393
RANGES: 1-393
PLACES:
- none

FILE: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md
LINES: 534
RANGES: 1-500, 501-534
PLACES:
- 470 | Accept or decline the five-part repair process | "The offer must list the five phases and ask one yes/no question"
- 476 | Revise the plan or accept it unchanged after review concerns | "surface them and ask the user whether to refactor or accept-as-is"
- 477 | Approve execution of the repair plan | "Wait for explicit user sign-off"
- 492 | Accept the repair process before it starts | "wait for explicit user acceptance before starting"

FILE: src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json
LINES: 41
RANGES: 1-41
PLACES:
- none

FILE: src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md
LINES: 89
RANGES: 1-89
PLACES:
- none

FILE: src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md
LINES: 165
RANGES: 1-165
PLACES:
- 36 | Accept, decline, or redirect the repair process | "Would you like to run the full remediation chain on these findings?"
- 98 | Execute the reviewed plan or revise it first | "Proceed to Phase D (execute) or refactor the tasklist first?"
- 99 | Revise the plan to address concerns or override them and proceed | "Refactor the tasklist to address these, or override and proceed?"
- 111 | Wait for the user to confirm execution has finished | "The skill will wait. When execution completes, reply 'done' or"
- 135 | Choose what to do after the final review fails | "ask the user how to proceed (re-run Phase D? Open a new review? Bail?)."

FILE: src/superclaude/skills/sc-auggie-review-protocol/refs/severity-rubric.md
LINES: 172
RANGES: 1-172
PLACES:
- none

FILE: src/superclaude/skills/sc-bare-review/SKILL.md
LINES: 80
RANGES: 1-80
PLACES:
- none

FILE: src/superclaude/skills/sc-bare-review/refs/templates/bare-review-output.md
LINES: 135
RANGES: 1-135
PLACES:
- none

FILE: src/superclaude/skills/sc-brainstorm-protocol/SKILL.md
LINES: 440
RANGES: 1-440
PLACES:
- 135 | Answer a batch of brainstorming questions, with a pause in interactive mode | "Present batch via chat. Wait for user response if `--interactive`"
- 329 | Choose architecture design or direct execution as the next step | "Next: /sc:design @<output>/merged-requirements.md, or /sc:implement for direct execution."
- 402 | Choose a supported handoff after requesting the removed handoff | "User must choose `design` or `none`"
- 434 | Answer when a required handoff skill is missing | "Silently downgrade missing handoff skills (STOPs and asks user)"

FILE: src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md
LINES: 170
RANGES: 1-170
PLACES:
- none

FILE: src/superclaude/skills/sc-brainstorm-protocol/refs/handoff-routing.md
LINES: 173
RANGES: 1-173
PLACES:
- 155 | Choose between the following architecture-design and direct-execution suggestions | "Print text-only next-step suggestions:"

FILE: src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md
LINES: 222
RANGES: 1-222
PLACES:
- 42 | Identify the starting point for the code change | "1. What's the entry point — a specific file/function, or a feature you want to introduce?"
- 43 | Choose the scope of the code change | "2. What's the scope: single-module change, cross-module refactor, or new subsystem?"
- 44 | Identify the behavior to prevent or add | "3. What's the failure mode you're trying to prevent / behavior you're trying to add?"
- 45 | State constraints imposed by existing code | "4. (standard+) Any non-negotiable constraints from existing code (API stability, backward compat, performance SLO)?"
- 46 | Define completion | "5. (standard+) What does \"done\" look like — a passing test? a deployed feature? a code review?"
- 49 | Identify existing implementations to follow or replace | "6. Are there existing implementations in the codebase that this should align with or replace?"
- 50 | Identify who uses the code | "7. Who consumes this — internal callers, external API users, or both?"
- 51 | Choose the kinds of tests needed | "8. What's the test surface — unit, integration, e2e, or all three?"
- 52 | State deadlines or other pressures | "9. Is there a deadline or other forcing function?"
- 53 | Describe how to reverse a faulty change | "10. What's the rollback plan if this change misbehaves in prod?"
- 56 | Explain why the simplest working version is insufficient | "11. What's the simplest version that could work? Why isn't that enough?"
- 57 | Identify the riskiest assumption | "12. What's the riskiest assumption baked into the topic?"
- 58 | Explain how more or less time changes the scope | "13. If I gave you 2x the time, what would you change? If I gave you 0.5x, what would you cut?"
- 59 | Identify the risk an outside reviewer would highlight | "14. What would an independent reviewer from another team flag as the riskiest part of this?"
- 60 | Identify likely maintenance omissions | "15. What would a future maintainer curse you for missing?"
- 61 | Choose whether to follow or depart from a nearby pattern | "16. Is there an existing pattern in adjacent code that we should mirror or deliberately break from?"
- 62 | Name a measure of success in production | "17. What metric would prove this worked in prod?"
- 63 | Describe the worst behavior under stress or partial release | "18. What's the worst-case behavior under load / failure / partial rollout?"
- 64 | State outside technology constraints | "19. Any vendor / library / framework constraints I should know?"
- 65 | Identify conflicts with planned work | "20. What does this conflict with on the roadmap?"
- 71 | Establish the incident timeline | "1. When did it start? When was it detected? When was it resolved (if it is)?"
- 72 | Describe the impact on users | "2. What's the user-visible impact — error rate, latency, data loss, total outage?"
- 73 | Determine whether the incident recurs | "3. Was this a single event or a pattern (recurring)?"
- 74 | Identify recent system changes | "4. (standard+) Did anything change in the system recently — deploy, config, traffic, vendor?"
- 75 | Identify who detected the incident and how | "5. (standard+) Who first noticed, and how?"
- 78 | State the suspected cause and confidence in it | "6. What's the current hypothesis for root cause? How confident are you?"
- 79 | State supporting and contradicting evidence | "7. What evidence supports it? What evidence contradicts it?"
- 80 | Identify alternative explanations to investigate | "8. Are there parallel hypotheses worth probing?"
- 81 | Identify the extent of the incident | "9. What's the blast radius — single service, region, all users?"
- 82 | Describe the current temporary protection | "10. What's the mitigation currently in place?"
- 85 | Identify earlier detection opportunities | "11. What detection would have caught this earlier?"
- 86 | Identify missing or missed response instructions | "12. What runbook step did the on-caller miss or not have?"
- 87 | Weigh lasting prevention against a quick repair | "13. What's the structural prevention vs. tactical patch tradeoff?"
- 88 | Identify similar past failures | "14. Has this category of failure happened before — same system or different?"
- 89 | Compare repair cost with continuing operational effort | "15. What's the cost of full fix vs. ongoing operational burden?"
- 90 | Identify who approves the incident review | "16. Who needs to sign off on the post-mortem?"
- 91 | Identify policy, service-target, or compliance implications | "17. What policy / SLO / compliance angle does this touch?"
- 92 | Describe communication with affected users | "18. What's the comms plan for affected users?"
- 93 | Identify the simplest automated test that could have caught the failure | "19. What's the simplest test that could have caught this in CI?"
- 94 | Describe the ideal initial response | "20. If the on-caller had perfect knowledge, what would they have done in the first 5 minutes?"
- 100 | Describe the practical problem caused by the current architecture | "1. What problem is the current architecture causing? (not \"what's wrong\" but \"what hurts\")"
- 101 | Choose the extent of architectural change | "2. What's the scope of change — single service, service boundary, cross-system, or paradigm shift?"
- 102 | Rank architectural constraints | "3. What's the constraint hierarchy — performance, cost, complexity, time-to-market, vendor lock-in?"
- 103 | Identify maintainers and coordination needs | "4. (standard+) Who maintains the affected systems? Any cross-team coordination required?"
- 104 | Choose an acceptable migration approach | "5. (standard+) What's the migration tolerance — bulk rewrite, parallel run, gradual cutover?"
- 107 | Choose whether to adopt existing architectural patterns | "6. What architectural patterns are already in use in this codebase / org? Adopt or break from?"
- 108 | Describe effects on stored data | "7. What's the data model impact? Schema migration? Backfill?"
- 109 | Describe effects on public interfaces and compatibility | "8. What's the API/contract impact? Versioning strategy?"
- 110 | Describe operational changes | "9. What's the operational impact — new monitoring, alerts, runbooks?"
- 111 | Describe how to reverse the architectural change | "10. What's the rollback story?"
- 114 | Assess the design at larger and smaller scale | "11. What's the 10x scale stress on this design? What's the 0.1x?"
- 115 | Identify conflicts with the existing system | "12. What does this conflict with in the existing system?"
- 116 | Explain the rejected alternative | "13. What's the alternative we're rejecting and why?"
- 117 | Identify comparable work by others | "14. What's the prior art — what have similar orgs done?"
- 118 | Identify types of failure in the new architecture | "15. What's the failure-mode taxonomy at the new architecture?"
- 119 | Identify new connections and separation between parts | "16. Where are the new coupling points? Where are the new isolation points?"
- 120 | Estimate financial, engineering, and mental costs | "17. What's the cost in dollars + engineering-time + cognitive load?"
- 121 | Identify who can reject the change and whether they support it | "18. Who has veto authority on this? Have they bought in?"
- 122 | Name a measure of architectural improvement | "19. What metric would prove the new design works better?"
- 123 | Estimate the long-term cost of reversing the design | "20. What's the 2-year reversibility cost if we're wrong?"
- 129 | Identify the specific intended user | "1. Who is the user? Specifically — one persona, not \"everyone\"."
- 130 | Identify the user's need | "2. What job-to-be-done does this feature address?"
- 131 | Choose the main success measure | "3. What's the success metric (north-star, not vanity)?"
- 132 | Separate the smallest useful release from the full vision | "4. (standard+) What's the MVP scope vs. the full vision?"
- 133 | Describe what users do without the feature | "5. (standard+) What does the user do today instead of using this feature?"
- 136 | Identify competitors and substitutes | "6. What's the competitive landscape? Direct competitors, indirect substitutes?"
- 137 | Explain pricing or revenue plans | "7. What's the pricing/monetization angle (if any)?"
- 138 | Compare building, buying, and partnering | "8. What's the build-vs-buy-vs-partner analysis?"
- 139 | Choose how the product reaches customers | "9. What's the GTM motion — viral, sales-led, product-led?"
- 140 | Define when to retire the feature | "10. What's the deprecation/sunset criteria if this fails?"
- 143 | Identify the riskiest product assumption | "11. What's the riskiest assumption — usage, willingness-to-pay, retention, viral coefficient?"
- 144 | Identify early signs of success | "12. What's the leading indicator we'd see in week 1, week 4, week 12?"
- 145 | Estimate support, documentation, and training work | "13. What's the support / docs / training burden?"
- 146 | Identify the internal supporter and their interests | "14. Who's the internal champion? What stakes do they have?"
- 147 | Identify policy, legal, and privacy concerns | "15. What policy / legal / privacy considerations?"
- 148 | Define international and accessibility coverage | "16. What's the international / accessibility / a11y scope?"
- 149 | Describe likely public user complaints | "17. What does an unhappy user post on social media about this feature?"
- 150 | Identify conflicts with planned work | "18. Where does this conflict with existing roadmap?"
- 151 | Identify other features enabled or blocked | "19. What other features does this unlock or block?"
- 152 | Choose the smallest useful product experiment | "20. What's the smallest experiment that would tell us this works?"
- 158 | Describe the current process | "1. What's the current process — concretely, step by step?"
- 159 | Identify problems in the current process | "2. What hurts about it — friction, gaps, redundancies, missed signal?"
- 160 | Identify affected roles | "3. Who is affected — by role, not by name?"
- 161 | Explain earlier attempts and why they failed | "4. (standard+) What's been tried before? Why didn't it stick?"
- 162 | State how process health is measured | "5. (standard+) What's the current measure of process health?"
- 165 | Choose whether to change tools, behavior, or both | "6. What's the change scope — tooling, behavior, both?"
- 166 | Identify the new process owner | "7. Who owns the new process?"
- 167 | Choose how the process will be adopted | "8. What's the adoption strategy — top-down, bottom-up, opt-in?"
- 168 | Identify missing training and documentation | "9. What's the training / documentation gap?"
- 169 | Define success at later checkpoints | "10. What's the success metric after 30/60/90 days?"
- 172 | Identify the replaced process and what will be missed | "11. What process is this replacing? What ceremony will be missed?"
- 173 | Assess the fit with how the team works | "12. What's the cultural fit — does this match how this team actually works?"
- 174 | Assess the consequences of partial adoption | "13. What's the failure mode if half the team adopts and half doesn't?"
- 175 | Describe the process after initial enthusiasm fades | "14. What does this look like in 6 months when the initial enthusiasm fades?"
- 176 | Assess dependence on the process owner | "15. What's the bus-factor of the process owner?"
- 177 | Describe connections to existing tools | "16. What's the integration with existing tooling?"
- 178 | Identify audit and compliance implications | "17. What's the audit / compliance angle?"
- 179 | Assess whether other teams can reuse the process | "18. What's the org-wide replicability if this works?"
- 180 | Identify the strongest likely criticism | "19. What's the worst critique a senior engineer would give?"
- 181 | Choose the smallest trial | "20. What's the smallest pilot we could run?"
- 187 | Identify the decision the research supports | "1. What decision does this research need to inform?"
- 188 | Name the candidate options | "2. What are the candidate options — name them."
- 189 | Rank the evaluation criteria | "3. What evaluation criteria matter most? Rank them."
- 190 | State the decision deadline and cost of delay | "4. (standard+) What's the decision deadline? What's the cost of delay?"
- 191 | Identify the decision-maker and required evidence | "5. (standard+) Who decides, and what evidence do they need?"
- 194 | Separate known facts from research gaps | "6. What's already known vs. what needs to be researched?"
- 195 | Choose authoritative sources | "7. What sources are authoritative — official docs, blog posts, papers, benchmarks?"
- 196 | Choose breadth or detailed comparison | "8. What's the depth — survey of options or deep dive on top 2?"
- 197 | Estimate how costly each option is to reverse | "9. What's the reversibility cost of each option?"
- 198 | Define when a practical comparison is warranted | "10. What's the proof-of-concept threshold for a real bake-off?"
- 201 | Identify an existing preference and its reason | "11. What option are you implicitly biased toward? Why?"
- 202 | Identify a skeptic's preferred option | "12. What option would a skeptic pick?"
- 203 | Estimate the cost of reversing each option after a year | "13. What's the 1-year reversibility cost of each option?"
- 204 | Assess the surrounding tools and community for each option | "14. What's the ecosystem health of each option?"
- 205 | Assess hiring and staffing implications | "15. What's the talent / hiring impact?"
- 206 | Identify other people who must contribute | "16. What internal stakeholders need to weigh in?"
- 207 | Identify other decisions constrained by this choice | "17. What other decisions does this lock in?"
- 208 | Identify constraint priorities that change the preferred option | "18. What constraint hierarchy reveals different winners?"
- 209 | Consider rejecting all options or waiting | "19. Is there a 'none of the above' / 'wait' option?"
- 210 | Choose the smallest experiment that could disprove the leading choice | "20. What's the smallest experiment to falsify the top candidate?"
