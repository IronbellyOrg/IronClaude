# Research (light): practices that catch "works in dev, fails in a fresh or unbound environment"

Source: returned by the deep-research agent (it had no Write tool); saved here by the orchestrator, content unchanged except this header. quality_tier: primary (Tavily). Pages marked "opened" were read with Tavily extract.

**1. Pre-mortem**
- What it is: the team assumes the project has already failed and lists the reasons why, before the plan is final.
- What it catches: doubts people privately hold but won't raise in a normal review, such as an assumption that only one session or resource exists.
- Cost: a short meeting; quality depends on who is in the room.
- Source: https://hbr.org/2007/09/performing-a-project-premortem (opened; only the abstract was available: "reluctant to speak up", "safe for dissenters"). The 30% figure comes from secondary blogs (unverified), such as https://resources.rework.com/libraries/project-management/pre-mortem.

**2. Environment and lifecycle test matrix (cold start, restart, fresh session)**
- What it is: run the same scenarios across states like clean start, restart and more than one resource, instead of only the developer's warm state.
- What it catches: failures that need a different state or a second resource. A study of 198 production failures in distributed systems found almost all reproduce on 3 or fewer nodes, and 77% need more than one input event, with the order mattering.
- Cost: the matrix grows as states multiply, so a short list of risky states is needed. Error-path tests are cheap. The authors say to run integration tests with a small number of nodes, "but greater than one".
- Sources: https://neverworkintheory.org/2014/10/09/simple-testing-can-prevent-most-critical-failures.html (opened); https://12factor.net/dev-prod-parity (opened): small differences between dev and production backing services let "code that worked and passed tests in development" fail in production.
- Gap: no source found that names a "fresh-session test matrix" as its own practice. Treat that name as unverified; the two sources support the idea but are not a named method.

**3. Contract tests versus mocks and fakes at boundaries**
- What it is: check that the test double returns what the real counterpart returns, for example with Pact.
- What it catches: drift between the test double and the real thing, where every mock-backed test passes and production breaks.
- Cost: setup and upkeep per boundary. It fits two-party APIs best; the Pact docs call the alternative "expensive and brittle integration tests".
- Source: https://docs.pact.io/ (opened).
- Limit: a contract test checks the messages between two parties. It would not catch "automation launches a new session" unless that launch is itself modelled as a boundary.

**4. End-to-end acceptance of the real entry point as the last plan task**
- What it is: the final step runs the shipped entry point against a real, clean environment and no mocks.
- What it catches: wiring and environment gaps that unit tests assume away.
- Cost: end-to-end tests are slow and flaky, and failures are hard to trace. Google advises a small number, about 10% of tests (the 70/20/10 split is a rough guide).
- Sources: https://testing.googleblog.com/2015/04/just-say-no-to-more-end-to-end-tests.html (opened; the extract returned mostly reader comments, so the cost points rest on search snippets of the same page: weakly verified).
- The "last task of a plan" placement is the researcher's inference, not something a source states (unverified).

**5. Design-review checklists with "what is different in production" questions**
- What it is: a fixed list of questions asked before launch, such as what happens when a machine dies, how to restart without affecting users, and how backend failures are detected.
- What it catches: restart and failure behaviour, and load or capacity gaps, that nobody tested.
- Cost: low per review, but a checklist filled in without evidence gives false comfort. https://www.cloudforgeconsult.com/articles/production-readiness-review-checklist says "a completed checklist with no evidence behind it is not a review" (search snippet only: unverified).
- Source: https://sre.google/sre-book/launch-checklist (opened): includes "How to terminate or restart without affecting clients or users".

**Takeaway:** practices 2, 4 and 5 fit the defect class directly; practice 1 finds the assumption early; practice 3 helps only where the gap is a boundary between two parties.
