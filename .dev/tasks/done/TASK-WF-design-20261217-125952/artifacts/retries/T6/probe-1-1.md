40ad2896db86826c77ee7cfcaf84bacac0bdcf0f
family=diff-base-order
defect form: two places of the skill state a diff base and they disagree (the tag, the stored anchor, --since)
search: grep -n -E 'diff base|baseline tag|prev_base|prev_tag' src/superclaude/skills/sc-post-release-protocol/SKILL.md
before:
118:- **Detect previous release tag** (for additive mode): call `uv run --no-project python "<skill base>/scri
150:- **Additive (subsequent runs)** — `FOUND`: a complete manifest names a tag below `<version>`. Judge the
154:**The diff base.** It is, in order: `--since` when given; else the baseline's stored `anchor_commit` when 
coupled sites: the Wave 0 baseline bullet, the Wave 1 Additive bullet and The diff base paragraph of SKILL.md; the Diff base section and Step 1 of refs/additive-diff.md
after:
118:- **Detect previous release tag** (for additive mode): call `uv run --no-project python "<skill base>/scri
150:- **Additive (subsequent runs)** (`FOUND`): a complete manifest names a tag below `<version>`. Judge the b
154:**The diff base.** It is, in order: `--since` when given; else the baseline's stored `anchor_commit` when 
