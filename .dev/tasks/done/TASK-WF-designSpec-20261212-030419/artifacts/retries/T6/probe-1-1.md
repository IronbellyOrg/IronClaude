afaa882a3a452ab5151e892713f767cb969ece95
family=relay-limit-scope
defect form: a sentence that states the Relay limit (bound coordinator, Task brief, date) without saying it applies to a Ruling only
command: grep -rn "limited to the coordinator now bound\|coordinator now bound to the" docs src plugins tests
before (touched files plus AC-named files, run before the fix): docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:725 only (src/superclaude/core/WORKER-CONTRACT.md:61 states it correctly with "for a Ruling"; lines 719 and 888 do not state the limit)
coupled sites: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:719 and :888 (cite the three channels only, no limit); ledger.md:68 and qa.md:256 (point to "the Relay limit of WC-3" without restating it)
after: grep -rn "limited to the coordinator now bound\|coordinator now bound to the" docs src plugins tests -> docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:725 (now says "and, for a Ruling, limited to"), src/superclaude/core/WORKER-CONTRACT.md:61 and :351 (both state it for a Ruling)
