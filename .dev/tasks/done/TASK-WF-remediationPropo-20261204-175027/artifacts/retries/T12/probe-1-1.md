a4ca4c37b606d989b2f0a77fd329e66becdb91c3
family: route-caller-regenerations
defect form: the text that tells the caller of `route` to read `regenerations` from the superseded package and pass `--regenerations` is missing from remediation.md
command: grep -n -e "--regenerations" src/superclaude/skills/sc-workflow-protocol/refs/remediation.md src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md src/superclaude/skills/sc-workflow-protocol/SKILL.md
before-output:
src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:27: ... the caller of `route` passes it as `--regenerations`
coupled sites (other lines that state or depend on the rule): remediation.md line 28 (the `REM route` usage line) and SKILL.md Wave 4R (line 101); both are owned by Task 13 and are not edited here.
after-output:
src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:88: ... The caller of `route` reads the same key from the contract of the package being superseded (0 when it is absent) and passes it as `--regenerations <n>`, so the cap can be reached.
src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:27: ... the caller of `route` passes it as `--regenerations`
