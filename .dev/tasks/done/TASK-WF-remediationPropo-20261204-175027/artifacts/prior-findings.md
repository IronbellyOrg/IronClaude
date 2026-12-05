# Change order 4 (coordinator, 2026-12-04, in chat): fix follow-up F6

The coordinator ordered the plan changed so the gate's default base ref comes from the repository's own default branch (or the claim's recorded base), never a hard-coded origin/integration, with a test for a repository whose default branch is not integration. This is a repair of a Medium finding made on the coordinator's explicit order; the route rule does not require it. Counts for the record: blocking 0, medium 1 (F6), note 0. The other three Medium follow-ups (F3, F4, F5) stay recorded and unchanged.
