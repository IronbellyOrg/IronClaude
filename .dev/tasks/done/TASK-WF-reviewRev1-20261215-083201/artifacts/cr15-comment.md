# CR-15 comment on issue 1379

- URL: https://github.com/IronbellyOrg/IronClaude/issues/1379#issuecomment-7730107407 (posted 2026-12-15, read back through the comments endpoint)
- No design file was edited. Text posted, unchanged:

> Question for the owner of this issue: does it cover the size words in the branch identity design?
> 
> The design is `.dev/designs/20261210-identity-file/design.md` on the branch `clayphi/release-identity-file`. This issue lists the branch-names file and staging parity as in scope, and the design still states sizes as if they were targets. Six places, quoted from the design (line numbers as of that branch today):
> 
> 1. Line 19: "about 12 lines of `configparser`" (the one reader in `src/superclaude/cli/branch_roles.py`).
> 2. Line 34: "one read-only script, about 160 lines, not a skill and not installed" (`scripts/staging_parity.py`).
> 3. Line 38: "Model skill for style: `sc-closeout-protocol` (127 lines, 13 files, 3 scripts)" and "Nothing here comes near that ceiling."
> 4. Line 210: "(slice 4, `test_staging_parity.py`, about 50 lines)".
> 5. Line 212: "**Size against the ceilings.**" followed by "1 module (about 12 lines of code), 1 script (`scripts/staging_parity.py`, about 160 lines, slice 4), 5 test files counting `__init__.py` (about 230 lines in all)".
> 6. Line 323: "### 13.2 The parity script: `scripts/staging_parity.py` (about 160 lines)".
> 
> The design lives on another branch, so the branch-identity fix for issue 1388 does not edit it. Please say which applies:
> 
> - Covered: this issue's inventory lists the design text and removes the words. Nothing more is needed from issue 1388.
> - Not covered: the design owner edits the six places separately, and this issue's inventory lists the design under "Not edited here".
> 
> Pull request 1381 is the one that removes the limits, so the answer decides whether the design text goes with it.
