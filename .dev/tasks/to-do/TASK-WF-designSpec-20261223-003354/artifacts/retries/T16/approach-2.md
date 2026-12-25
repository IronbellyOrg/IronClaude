e0d6124cc31eb464b1be3bc7b1f7cae6a876337c
Implementer claims (labelled; not verified by the reviewer):
- prepare checks the environment, roles, route proof, agent files and briefs before creating anything, copies the briefs, computes the policy hash and reuses an unchanged published run.
- Added item: prepare writes chunks/<id>.txt and page files and names them under chunk_files in its JSON.
- The Task 12 to 15 tests got explicit context fixtures through a shared helper in test_review_handoff_prepare.py and local fixtures.
- A1 fix (parent): five schema ids added to SCHEMA_IDS. A2 repair (parent): removed the test lines that read the committed roles file through a non-seam context object.
- A2 failed on F16.3: the test roles fixtures inherit the committed file's route_proof for unproven models.
- 507 handoff tests pass, 1 skipped, and ruff passes at the failed tree.
