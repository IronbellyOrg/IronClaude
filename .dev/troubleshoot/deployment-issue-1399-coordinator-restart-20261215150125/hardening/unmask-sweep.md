# HC3 Unmask / Sweep / Classifier Card

Status: **N/A with rationale**: the classifier to be hardened (the verb's coordinator-title check, CH-07) does not exist yet, so its fixtures cannot be run; the sibling family is enumerated now and the required fixtures are carried into the implementation as acceptance rows.

| Field | Value |
|---|---|
| anchor_failure | the live Coordinator terminal title is `COORD-Ironclaude-2` (tier1-observation O11) while the script's title test looks for `COORD-IronClaude` (`coordinator-ensure:71-74`, case-sensitive `contains`); the test never matched the real title |
| sibling_family_discovery_method | Grep for `COORD-|ORCH-|_names_project` over src/superclaude and a Read of the script; same-shape sites that match a coordinator name by text |
| K_true | 3: script title test (`coordinator-ensure:71-74`); `relay._names_project` (`relay.py:231-241`); the verb's planned title or prompt check (CH-07). A fourth name rule is the launch prompt `/rename COORD-{repo}` (`coordinator-ensure:39`), a producer of the name, not a matcher |
| K_swept | 0 of 3: no fixture exists yet (the verb is not built) |
| coverage_proof | none yet; the implementation tasklist must carry the fixtures below so that K_swept = K_true |
| positive_fixture | full artifact: an Orca terminal list with the standing session titled `COORD-IronClaude` and another connected Claude terminal titled `Coordinator-1213-...`: the check selects the standing one |
| sibling_negative_fixture | `COORD-IronClaude-tools` and `COORD-IronClaudeX` must not match `COORD-IronClaude` (word-boundary rule, as `relay._names_project` docstring); `incomplete`-style substring collisions are not behavior-controlling |
| full_artifact_mixed_fixture | one terminal list holding the positive, the near-miss, the live-title shape `COORD-Ironclaude-2`, a claim tab and an automation session; the expected answer for each row is recorded |
| severity_assertions_by_consumer | verb answer by consumer: the script `case` launches only on `create`; `keep`, `wait`, `extras`, `ambiguous`, `unknown` never launch (HALT for launch on every non-`create` answer); relay and coord_watch are unchanged (CONTINUE) |
| heuristic_cost_rationale | the title check is a heuristic over free text and it is only used to refuse to record an identity (`ambiguous`), never to launch; a false negative gives `ambiguous` (a person acts), a false positive could pin the wrong session, which is why the full-artifact fixture includes the claim-tab and automation rows |
