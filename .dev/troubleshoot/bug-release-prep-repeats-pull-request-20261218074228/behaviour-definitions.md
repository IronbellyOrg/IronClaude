# Behaviour definitions

| # | Primitive | Asserted behaviour | Defining artifact | Fetch query | Status |
|---|---|---|---|---|---|
| 1 | pr-submit held-draft exit report | prints the clear command in every held report | `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:135-140` ("Print it once, when the engage settles `confirmed`, and again in every held report (section 6)") and `:297-309` ("held ... Report the reason and the clear command"); `src/superclaude/commands/pr-submit.md:91-95` | none needed: the defining artifact is the instruction text of this checkout, read directly by the parent in this run (HEAD b675d633f); no remote fetch applies | fetched:local-source |
