- p1 | docs | 0.5 hours | src/superclaude/skills/sc-release-prep-protocol/SKILL.md | Explain a held draft and its reason in the Wave 3 exit and return contract, forbid repeating submission commands, and match the Will Not Do boundary while preserving the sentence limit and final result line.
- p2 | docs | 0.25 hours | src/superclaude/commands/release-prep.md | Match the command's Will Not boundary to the held-draft and no-command instructions.
- p3 | tests | 0.5 hours | tests/skills/test_release_prep_ends_at_open_pr.py | Add text checks for all requested sections and confirm they fail before the wording fix and pass afterward; assume the existing test structure supports these checks without changes elsewhere.
- p4 | verification | 0.5 hours |  | Run the focused test and requested regression, lint and source-copy consistency checks; assume no unrelated failures and no new model run that creates commits or a pull request.
- Total: 1.75 hours
Path verification: the initial root-folder Glob was blocked by the estimate guard; separate Glob checks in the three named folders confirmed all predicted files exist.
