# HC4 effective-input manifest

Status: N/A with rationale. No independent review gate here consumes an indirect selector that this fix changes: the fix adds a merge test inside `settle.sh` and does not alter how `/sc:reflect`, an audit or another reviewer chooses the surface it reviews. The later `/sc:reflect --mode post` run that checks the implementation takes its own selector (`--diff <baseline_ref>`, see HC5) and must record its own manifest; that is HC5's concern, not this fix's.

- selector_command: not applicable to this fix
- included_files / runtime_surface_claim: not applicable (the runtime surface is `settle.sh` and the files listed in contract-ledger.md)
