# Reviewer 2 card (persona qa, model class haiku). Saved verbatim by the orchestrator on receipt.
reviewer: 2
persona: qa
verdict: FAIL
findings:
  - id: Q1
    grade: Blocking
    blocking_reason: Missing
    claim: "Drift: the producer test task allows completion without the required test that sends a settled Orca row through the real JSON producer and checks that its lifecycle remains settled."
    evidence: "source.md:30 requires this test; tasklist lines 60-66 substitute separate classifier and field-presence tests and explicitly permit omitting the combined test; tests/sweep/test_watch_contract.py:30-59 builds its payload from a person session, not a settled Orca worker."
    consequence_if_corrected: "Completion requires checking the settled worker's actual JSON output, rather than accepting two separate tests that do not establish that result."
    suggested_fix: "Replace the fallback acceptance bullet with a mandatory test that builds a settled Orca row, passes it through the real JSON producer, and asserts that the matching output row has lifecycle equal to settled."
  - id: Q2
    grade: Note
    blocking_reason: null
    claim: "The cleaned-row test task cites an existing direct Row construction that is not present at the cited location."
    evidence: "tasklist line 94 claims that the existing tests show direct keyword construction; tests/coord_watch/test_observation.py:286-326 instead constructs rows through the observation helper."
    consequence_if_corrected: "The implementation instructions point to a real construction example; the required test behaviour does not change."
    suggested_fix: "Remove the inaccurate parenthetical and direct the implementer to the Row definition for its required arguments."
  - id: Q3
    grade: Note
    blocking_reason: null
    claim: "The five numbered requirements are covered in substance but are not attached to the corresponding plan tasks."
    evidence: "source.md:24-27 names the five requirements; tasklist lines 30-38 cover their observation cases without those identifiers; artifacts/reflect-pre-1/artifacts/coverage-matrix.md:11-19 records the missing identifiers and the content matches."
    consequence_if_corrected: "The requirement coverage becomes directly traceable without changing implementation scope or test behaviour."
    suggested_fix: "Add the existing requirement identifiers beside the matching acceptance bullets."
verified_ok:
  - "The observation tests cover both exemptions together, invalid lifecycle values, mixed reasons, look-alike sources, other unread notes, cut worker output, transcript gaps, worker-list gaps, and unscanned Git status sources: tasklist lines 30-41."
  - "The plan requires first-scan seeding, repeated healthy scans, and refusal to seed over an outside-root contract gap: tasklist lines 49-56."
  - "The cleaned-row tests distinguish a finished baseline from a working baseline and preserve notification of a new decision: tasklist lines 94-100."
  - "The replay script calls the production observation and tick functions with temporary state and a recording sender: artifacts/replay_tick.py:8-24."
checked: "Reviewed all ten acceptance bullets and all seven tasks, the supplied coverage matrix, the named test helpers, the lifecycle output field, the replay inputs, and the recorded unfixed result. No commands or tests were run. Type-error verification remains unconfirmed because the inspected evidence does not establish whether the planned lint target checks types."
self_confidence: 0.96
