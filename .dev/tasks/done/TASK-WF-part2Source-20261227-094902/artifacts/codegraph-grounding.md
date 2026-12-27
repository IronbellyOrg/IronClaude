# Codegraph grounding

## Run state

- index_state: error (changes since index unknown)
- checked_at: 2026-12-27T09:49Z
- access: none
- token: graph:parse_failed

## Resolved symbols

Read with Grep: the `reuse:` lines of G09, G15 and release/README.md, line 5 of G09 and G15, the two 5.0.0 guides.

## Dependents

- `tests/skills/test_release_testing_step_files.py::test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy` reads every `reuse:` line.
- `docs/designs/sc-release-testing.md:235` quotes a D09 path as an example; part 5 holds it.

## Pre-check

Named files exist; the two copies do not exist yet. No relative links in D09 or D14.
