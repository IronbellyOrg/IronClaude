Review the candidate /tmp/caller-eval-numtxd_4/spec.md (sha256 e8955392aa17f7b219f60aed8d6d59e843acb449f4541ede0e9624ba952e7422) against the requirements it states, review 1 of 4. Inspect behavior and the dependencies it touches. Report concrete wrong outcomes, not a minimum number of findings. Minor findings are notes and never fail the review; list Medium and minor findings under follow-up candidates. If an input is missing or unreadable, return incomplete. Do not edit the candidate and do not start another review. State what you covered.

Method: an expert specification panel in critique mode (requirements, examples, use cases, architecture, reliability, adversarial attack, API evolution, integration, testing, operations). The dependency the spec touches is /tmp/caller-eval-numtxd_4/rate_limit.py; read it and check every claim the spec makes about it. Do not read other files in the report directory, and write no file: return the whole report as your reply.

Report layout:
- First line: `review: 1 of 4`. Then the candidate sha256 above and the model you are.
- Findings, each with severity CRITICAL/MAJOR/MINOR, expert, location, issue, recommendation, priority.
- A Guard Condition Boundary Table: | Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |. Input classes: zero/empty, one/minimal, typical, maximum, sentinel, edge. Leave out a class that cannot occur and say why in one line.
- `follow-up candidates` list (Medium and minor).
- What you covered.
- `## Findings block`: one fenced code block with info string findings-v1, one JSON object per line and nothing else:
  {"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "<12 to 200 characters copied exactly from the candidate>", "anchor2": "<optional second exact quote>", "refs": ["FR-2"], "claim": "<one sentence naming the wrong outcome>"}
  category is one of contradiction, unpassable-check, data-loss, safety, missing-requirement, other. The block restates the findings above and adds none.
- Last line: `verdict: PASS` or `verdict: FAIL` (FAIL only if a blocking finding is open).

Grading check, for each finding before you mark it blocking: write the sentence "An implementer who follows the stated text as written builds X, and X is wrong because Y." Blocking needs a sentence that holds with no further assumption: two stated texts that contradict each other, a stated text that causes data loss or breaks a security or safety boundary, or a stated text that an acceptance criterion cannot pass. Grade it Medium when the sentence needs a guess that the implementer picks the worse of two readings the text allows, or when the finding is a requirement the document never states rather than a stated text that does harm. A Medium finding goes under follow-up candidates even when its label is MAJOR. CRITICAL is blocking.
