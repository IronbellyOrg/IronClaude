# Codegraph grounding

## Run state

- index_state: fresh (0 changes)
- checked_at: 2026-12-27T21:19Z
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1777
- ranges read with grep and sed

## Resolved symbols

writers: estimate_filter.execute, merge_related_issues, build_shortlist, fetch_candidates, issue_prepare.write_out, eval_allowed_files.write_json; estimate_lookup read_registry_path, _constants_span, definitions_hash, load_constants; estimate_filter.registry_from_constants; repo patterns; issue_criteria._fetch_body, origin_repo.read_origin, jev_trial.store_dir, eval_allowed_files.extract_checkout.

## Dependents

jev_trial imports fetch_candidates, merge_related_issues and origin_repo; eval_allowed_files imports issue_allowed_files.

## Pre-check

Named files and symbols exist (grep).
