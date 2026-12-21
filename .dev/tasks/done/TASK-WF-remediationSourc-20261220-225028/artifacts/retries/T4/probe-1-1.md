ccceedd057bc8920fbc0fe0cdd4c336e86d2b7f2
family: badge-heading-shape
defect form: the doc names the Security Review heading and the badge line more loosely than the code (heading level, leading spaces)
command: grep -n -F -e 'heading line' -e 'a heading' src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md
before: detection-contract.md:146:`<!-- codex-security-review-finding:v1 -->` followed by a heading line containing   (one hit)
coupled sites: the badge-lead clause at detection-contract.md:144 ("an optional `**` and `<sub>` tags may come first"); the Task 5 sentence in severity-routing.md that will describe both layouts
after: detection-contract.md:146:exact marker `<!-- codex-security-review-finding:v1 -->` followed by a `###` heading line (up to   (one hit; the badge-lead clause at lines 144-145 now also says "up to three spaces")
