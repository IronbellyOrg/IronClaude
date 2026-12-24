107d221baaf14ce879acda1a083d061951ba7fc3

family: audit-line-wording
defect: a sentence about the routing order or its log line that the new code makes false
search: grep -n -i -e "in its order" -e "ends in .answered" -e "failover order" docs/reference/model-aliases.md src/superclaude/skills/cc*-tag/MODEL-TIERS.md
before:
  docs/reference/model-aliases.md:185 "ends in `answered`"
  docs/reference/model-aliases.md:208 "that tier's list in its order"
  src/superclaude/skills/cc*-tag/MODEL-TIERS.md table header "Models in failover order"
coupled: model-aliases.md:208 and the MODEL-TIERS.md table state the order the same change altered
after: line 185 names the "-> <GLM model>; answered" form, line 208 says GLM is tried last, and a line above the table says the same
