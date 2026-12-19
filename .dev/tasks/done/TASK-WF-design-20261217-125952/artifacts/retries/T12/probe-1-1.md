Probe of F1.1 (A1 review r1-1), read before the fix pass.
Claim: Step 6 of the release page says a repair run keeps the stored anchor "so it looks at the changes since that anchor and not only since the previous tag".
Read: src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md "Diff base" (the base of a run is --since, else the BASELINE manifest's stored anchor, else the baseline tag): a repair run looks at changes since the previous release's anchor, not this version's stored anchor.
Read: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py stub, carry rule (lines 742-746): a tag-route run beside a finished same-version manifest copies that manifest's anchor into its own manifest, so a repair run never destroys it.
Result: the finding is confirmed. The kept anchor serves the NEXT release's update, not the repair run's own diff. Fix: reword the sentence to the carry rule.
