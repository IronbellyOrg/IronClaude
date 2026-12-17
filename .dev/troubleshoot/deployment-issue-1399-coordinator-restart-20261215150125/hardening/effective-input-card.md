# HC4 Effective-Input Manifest

Status: **N/A with rationale**: HC4 applies when an independent review, audit or reflect gate consumes an indirect selector to choose the surface it reviews. The proposed change has no such gate: the owner's acceptance is a direct restart check of the real system, and the later `/sc:reflect --mode post --diff <baseline_ref>` is run by a person on the whole diff against a recorded `baseline_ref` (Wave 6 Phase C), not through a selector inside this change.

| Field | Value |
|---|---|
| selector_command / selector_cwd | none in the proposed change |
| base_ref / head_ref | recorded at Wave 6 Phase C (`git rev-parse HEAD` at plan time); not selected by this change |
| dirty_files / staged_files / unstaged_files | not applicable at diagnosis time |
| included_files | not applicable |
| excluded_foreign_commits | not applicable |
| runtime_surface_claim | not applicable (no selector) |
| intersection_proof | not applicable; if an implementation step later adds a selector that chooses what a review reads, HC4 becomes applicable and this card must be rebuilt |
| validation_command / validation_result | none |
