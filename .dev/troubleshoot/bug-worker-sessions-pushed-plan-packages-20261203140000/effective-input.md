# HC4 Effective-Input Manifest

Status: N/A with rationale.

Rationale: HC4 applies when an independent review, audit or reflect gate consumes an indirect selector to choose the surface it reviews. In this escape the review consumed the plan files it was handed (`--spec source.md --tasklist <plan>.md`) and produced a verdict; the failure is at publication, not at the choice of review surface. No selector command, base ref or head ref is involved.

Related gap recorded (not a wave failure): the verdict is not bound to the plan text it reviewed. In issue 706 the plan text was edited after its review (commit c3baea944, 12 findings fixed, no new `/sc:reflect` run; `result-plan.md`), and the contract still carried the earlier verdict. A publish gate that reads only `review_verdict` and `open_blockers` cannot tell that a passing (or failing) verdict no longer matches the text. If the owner wants that closed, the contract would carry a digest of the reviewed plan and the gate would compare it. This is listed as an open point for the proposal, not designed here.

| Field | Value |
|---|---|
| selector_command / selector_cwd | not applicable (no indirect selector) |
| base_ref / head_ref | not applicable |
| dirty_files / staged_files / unstaged_files | not applicable |
| included_files | the plan package files named in the reflect call |
| excluded_foreign_commits | not applicable |
| runtime_surface_claim | the plan package that is about to be published |
| intersection_proof | not applicable |
| validation_command / validation_result | not applicable |
