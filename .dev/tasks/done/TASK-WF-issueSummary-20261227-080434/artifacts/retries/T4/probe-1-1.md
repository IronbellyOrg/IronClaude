9ff968863146264fa01eba1043d8d3b3306688eb
families: inline-check-order
defect form: a file is written or changed after the output check, then posted unscanned
search: grep -n -E "inline-<n>|secret-scan outputs|before anything is posted|inserts .Reviewed commit" src/superclaude/skills/sc-auggie-review-protocol/SKILL.md
before: the check sits at line 114 (before posting); inline files are written at Wave 4 step 1, after the summary post; the moved-head note changes REVIEW.md after Wave 3
coupled sites: the Output check bullet of the Secret scan section, Wave 4 step 1, the skill text test
after: the check bullet orders inline files written before the check and a rerun after any later change (SKILL.md, Output check); the skill test holds both sentences
